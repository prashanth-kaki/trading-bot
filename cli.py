import sys
import click
import questionary
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text

from bot.orders import place_order
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price
from bot.logging_config import setup_logging, get_logger

console = Console()

@click.command()
@click.option('--symbol', help='Trading pair symbol (e.g., BTCUSDT)')
@click.option('--side', type=click.Choice(['BUY', 'SELL'], case_sensitive=False), help='Order side')
@click.option('--order-type', type=click.Choice(['MARKET', 'LIMIT', 'STOP_MARKET'], case_sensitive=False), help='Order type')
@click.option('--quantity', type=float, help='Quantity to trade')
@click.option('--price', type=float, help='Price (required for LIMIT and STOP_MARKET orders)')
def main(symbol, side, order_type, quantity, price):
    """
    Binance Futures Testnet Trading Bot CLI.
    
    If arguments are omitted, an interactive menu will prompt for details.
    """
    setup_logging()
    logger = get_logger("cli")
    
    console.print(Panel.fit("[bold cyan]Binance Futures Testnet Trading Bot[/bold cyan]", border_style="cyan"))

    try:
        if not symbol:
            symbol = questionary.text("Enter trading symbol (e.g. BTCUSDT):").ask()
        symbol = validate_symbol(symbol)

        if not side:
            side = questionary.select(
                "Select order side:",
                choices=["BUY", "SELL"]
            ).ask()
        side = validate_side(side)

        if not order_type:
            order_type = questionary.select(
                "Select order type:",
                choices=["MARKET", "LIMIT", "STOP_MARKET"]
            ).ask()
        order_type = validate_order_type(order_type)

        if quantity is None:
            raw_qty = questionary.text("Enter quantity:").ask()
            quantity = validate_quantity(raw_qty)
        else:
            quantity = validate_quantity(quantity)

        if order_type in ["LIMIT", "STOP_MARKET"]:
            if price is None:
                prompt_text = "Enter limit price:" if order_type == "LIMIT" else "Enter stop price:"
                raw_price = questionary.text(prompt_text).ask()
                price = validate_price(raw_price, order_type)
            else:
                price = validate_price(price, order_type)

    except (ValueError, TypeError) as e:
        console.print(f"[bold red]Validation Error:[/bold red] {e}")
        logger.warning(f"Validation Error: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        console.print("\n[yellow]Operation cancelled by user.[/yellow]")
        sys.exit(0)

    summary_table = Table(title="Order Request Summary", show_header=True, header_style="bold magenta")
    summary_table.add_column("Parameter")
    summary_table.add_column("Value")
    
    summary_table.add_row("Symbol", symbol)
    summary_table.add_row("Side", side)
    summary_table.add_row("Type", order_type)
    summary_table.add_row("Quantity", str(quantity))
    if price:
        summary_table.add_row("Price / StopPrice", str(price))

    console.print(summary_table)

    confirm = questionary.confirm("Do you want to proceed with placing this order?").ask()
    if not confirm:
        console.print("[yellow]Order submission cancelled.[/yellow]")
        logger.info("Order submission cancelled by user.")
        sys.exit(0)

    with console.status(f"[bold green]Placing {side} {order_type} order for {symbol}...", spinner="dots"):
        try:
            response = place_order(
                symbol=symbol,
                side=side,
                order_type=order_type,
                quantity=quantity,
                price=price
            )
            
            console.print("\n[bold green]Order Placed Successfully![/bold green]")
            
            res_table = Table(title="Order Response Details", show_header=True, header_style="bold green")
            res_table.add_column("Field")
            res_table.add_column("Value")
            
            res_table.add_row("Order ID", str(response.get('orderId')))
            res_table.add_row("Status", str(response.get('status')))
            res_table.add_row("Executed Qty", str(response.get('executedQty')))
            avg_price = response.get('avgPrice', '0.0')
            res_table.add_row("Average Price", str(avg_price))
            
            console.print(res_table)
            
        except Exception as e:
            console.print(f"\n[bold red]Failed to place order:[/bold red] {str(e)}")
            console.print("Check logs/trading.log for more details.")
            sys.exit(1)

if __name__ == '__main__':
    main()
