import typer
import inquirer
from bot.orders import place_market_order, place_limit_order, place_stop_order

app = typer.Typer(help="CLI for Binance Futures Trading Bot", invoke_without_command=True)

def _validate_inputs(side: str, quantity: float, price: float = None) -> bool:
    """Validates the input parameters before making API calls."""
    if side.upper() not in ["BUY", "SELL"]:
        typer.echo("Error: Side must be either 'BUY' or 'SELL'.", err=True)
        return False
    if quantity <= 0:
        typer.echo("Error: Quantity must be greater than 0.", err=True)
        return False
    if price is not None and price <= 0:
        typer.echo("Error: Price must be greater than 0.", err=True)
        return False
    return True

def _validate_float(answers, current):
    try:
        val = float(current)
        if val <= 0:
            raise inquirer.errors.ValidationError('', reason='Value must be greater than 0')
        return True
    except ValueError:
        raise inquirer.errors.ValidationError('', reason='Must be a valid number')

def run_interactive_menu():
    """Runs the interactive prompt loop using Inquirer."""
    questions = [
        inquirer.List('order_type',
                      message="Which type of order do you want to place?",
                      choices=['MARKET', 'LIMIT', 'STOP_MARKET', 'Exit']),
    ]
    answers = inquirer.prompt(questions)
    if not answers or answers['order_type'] == 'Exit':
        typer.echo("Exiting interactive menu.")
        return
    
    order_type = answers['order_type']
    
    common_q = [
        inquirer.Text('symbol', message="Trading symbol (e.g., BTCUSDT)", validate=lambda _, x: len(x.strip()) > 0),
        inquirer.List('side', message="Order side", choices=['BUY', 'SELL']),
        inquirer.Text('quantity', message="Quantity to trade", validate=_validate_float),
    ]
    
    if order_type == 'LIMIT':
        common_q.append(
            inquirer.Text('price', message="Limit price", validate=_validate_float)
        )
    elif order_type == 'STOP_MARKET':
        common_q.append(
            inquirer.Text('stop_price', message="Stop price", validate=_validate_float)
        )
        
    ans = inquirer.prompt(common_q)
    if not ans:
        return
        
    symbol = ans['symbol'].upper().strip()
    side = ans['side']
    quantity = float(ans['quantity'])
    
    if order_type == 'MARKET':
        if not _validate_inputs(side, quantity): return
        typer.echo(f"Placing MARKET {side} order for {quantity} {symbol}...")
        order = place_market_order(symbol, side, quantity)
        if not order: typer.echo("Failed to place MARKET order.")
    elif order_type == 'LIMIT':
        price = float(ans['price'])
        if not _validate_inputs(side, quantity, price): return
        typer.echo(f"Placing LIMIT {side} order for {quantity} {symbol} at {price}...")
        order = place_limit_order(symbol, side, quantity, price)
        if not order: typer.echo("Failed to place LIMIT order.")
    elif order_type == 'STOP_MARKET':
        stop_price = float(ans['stop_price'])
        if not _validate_inputs(side, quantity, stop_price): return
        typer.echo(f"Placing STOP_MARKET {side} order for {quantity} {symbol} at stop price {stop_price}...")
        order = place_stop_order(symbol, side, stop_price, quantity)
        if not order: typer.echo("Failed to place STOP_MARKET order.")

@app.callback(invoke_without_command=True)
def main(ctx: typer.Context):
    """
    Binance Trading Bot CLI. Runs interactive menu if no command is specified.
    """
    if ctx.invoked_subcommand is None:
        run_interactive_menu()

@app.command()
def market(
    symbol: str = typer.Option(..., help="Trading symbol, e.g., BTCUSDT"),
    side: str = typer.Option(..., help="Order side: BUY or SELL"),
    quantity: float = typer.Option(..., help="Quantity to trade")
):
    """
    Place a MARKET order on Binance Futures Testnet.
    """
    # Validation step
    if not _validate_inputs(side, quantity):
        raise typer.Exit(code=1)

    typer.echo(f"Placing MARKET {side.upper()} order for {quantity} {symbol.upper()}...")
    order = place_market_order(symbol.upper(), side.upper(), quantity)
    
    if not order:
        typer.echo("Failed to place MARKET order.")

@app.command()
def limit(
    symbol: str = typer.Option(..., help="Trading symbol, e.g., BTCUSDT"),
    side: str = typer.Option(..., help="Order side: BUY or SELL"),
    quantity: float = typer.Option(..., help="Quantity to trade"),
    price: float = typer.Option(..., help="Limit price")
):
    """
    Place a LIMIT order on Binance Futures Testnet.
    """
    # Validation step
    if not _validate_inputs(side, quantity, price):
        raise typer.Exit(code=1)

    typer.echo(f"Placing LIMIT {side.upper()} order for {quantity} {symbol.upper()} at {price}...")
    order = place_limit_order(symbol.upper(), side.upper(), quantity, price)
    
    if not order:
        typer.echo("Failed to place LIMIT order.")

@app.command()
def stop(
    symbol: str = typer.Option(..., help="Trading symbol, e.g., BTCUSDT"),
    side: str = typer.Option(..., help="Order side: BUY or SELL"),
    stop_price: float = typer.Option(..., help="Stop price to trigger the order"),
    quantity: float = typer.Option(..., help="Quantity to trade")
):
    """
    Place a STOP_MARKET order on Binance Futures Testnet.
    """
    # Validation step
    if not _validate_inputs(side, quantity, stop_price):
        raise typer.Exit(code=1)

    typer.echo(f"Placing STOP_MARKET {side.upper()} order for {quantity} {symbol.upper()} at stop price {stop_price}...")
    order = place_stop_order(symbol.upper(), side.upper(), stop_price, quantity)
    
    if not order:
        typer.echo("Failed to place STOP_MARKET order.")

if __name__ == "__main__":
    app()