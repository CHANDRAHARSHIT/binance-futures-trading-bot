# Binance Futures Trading Bot CLI

A Python-based CLI tool for interacting with Binance Futures Testnet, featuring a modular architecture and enhanced UX.

## Features
- **Interactive CLI Menu:** A step-by-step guided interface for placing orders built with the `inquirer` library.
- **Direct CLI Commands:** Support for rapid order placement via terminal arguments.
- **Robust Error Handling:** Comprehensive error interception for API exceptions, visible in the generated logs.
- **Structured Logging:** All API requests, responses, and errors are permanently recorded in `trading_bot.log`.
- **Security:** Environment variable management isolating API credentials from the repository.

## Prerequisites
- Python 3.10 or higher
- Binance Futures Testnet API Keys (with Futures trading permissions)

## Setup Instructions
1. Clone the repository to your local machine:
   ```bash
   git clone <repository_url>
   cd trading_bot
   ```
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create and configure your environment variables:
   - Copy the `.env.example` (or create a `.env` file) in the root directory.
   - Add your Binance Testnet credentials:
     ```env
     BINANCE_API_KEY=your_api_key_here
     BINANCE_API_SECRET=your_api_secret_here
     ```

## Execution

### Interactive Mode
Simply run the module to launch the interactive prompt:
```bash
python -m bot.cli
```

### Direct CLI Commands
You can also bypass the interactive menu by passing arguments directly:
```bash
# Market Order
python -m bot.cli market --symbol BTCUSDT --side BUY --quantity 0.001

# Limit Order
python -m bot.cli limit --symbol BTCUSDT --side SELL --quantity 0.001 --price 85000

# Stop Market Order
python -m bot.cli stop --symbol BTCUSDT --side BUY --stop-price 60000 --quantity 0.001
```

## Assumptions
- The bot is designed strictly for the Binance Futures Testnet.
- The user has a valid API key configured with Active Futures permissions.
- Some order types (like `STOP_MARKET`) may depend on specific Algo-order permissions natively active in the Testnet match engine.

## File Structure
```text
trading_bot/
├── .env                  # Environment variables (ignored in Git)
├── .gitignore            # Git exclusion rules
├── README.md             # Project documentation
├── requirements.txt      # Python dependencies
├── trading_bot.log       # Application logs (tracked as proof of execution)
└── bot/                  # Main package logic
    ├── __init__.py       # Package initializer
    ├── cli.py            # Typer and Inquirer CLI entry points
    ├── client.py         # Binance Client instance & initialization
    └── orders.py         # Order execution and error handling logic
```