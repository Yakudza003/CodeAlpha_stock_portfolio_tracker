#!/usr/bin/env python3
"""
Stock Portfolio Tracker
A simple console application to track stock investments and calculate portfolio value.
"""

import csv
from datetime import datetime
from typing import Dict, List, Tuple

# Hardcoded stock prices dictionary
STOCK_PRICES = {
    "AAPL": 180.50,
    "TSLA": 250.75,
    "MSFT": 350.20,
    "GOOGL": 2800.00,
    "AMZN": 3200.15,
    "META": 300.80,
    "NVDA": 450.25,
    "NFLX": 500.60,
    "AMD": 120.30,
    "INTC": 45.90
}

class StockPortfolioTracker:
    def __init__(self):
        self.portfolio = {}  # Dictionary to store {stock_symbol: quantity}
        self.stock_prices = STOCK_PRICES
    
    def add_stock(self, symbol: str, quantity: int) -> bool:
        """Add a stock to the portfolio."""
        symbol = symbol.upper()
        
        if symbol not in self.stock_prices:
            print(f"❌ Stock '{symbol}' not found in our database.")
            print(f"Available stocks: {', '.join(self.stock_prices.keys())}")
            return False
        
        if quantity <= 0:
            print("❌ Quantity must be a positive number.")
            return False
        
        if symbol in self.portfolio:
            self.portfolio[symbol] += quantity
            print(f"✅ Updated {symbol}: Added {quantity} shares (Total: {self.portfolio[symbol]})")
        else:
            self.portfolio[symbol] = quantity
            print(f"✅ Added {symbol}: {quantity} shares")
        
        return True
    
    def calculate_portfolio_value(self) -> Tuple[float, List[Dict]]:
        """Calculate total portfolio value and individual stock values."""
        total_value = 0.0
        stock_details = []
        
        for symbol, quantity in self.portfolio.items():
            if symbol in self.stock_prices:
                price = self.stock_prices[symbol]
                value = quantity * price
                total_value += value
                stock_details.append({
                    'symbol': symbol,
                    'quantity': quantity,
                    'price': price,
                    'value': value
                })
        
        return total_value, stock_details
    
    def display_portfolio(self):
        """Display the current portfolio."""
        if not self.portfolio:
            print("📊 Portfolio is empty.")
            return
        
        print("\n" + "="*60)
        print("📊 YOUR STOCK PORTFOLIO")
        print("="*60)
        
        total_value, stock_details = self.calculate_portfolio_value()
        
        print(f"{'Stock':<8} {'Quantity':<10} {'Price ($)':<12} {'Value ($)':<15}")
        print("-" * 60)
        
        for stock in stock_details:
            print(f"{stock['symbol']:<8} {stock['quantity']:<10} ${stock['price']:<11.2f} ${stock['value']:<14.2f}")
        
        print("-" * 60)
        print(f"{'TOTAL PORTFOLIO VALUE':<30} ${total_value:<14.2f}")
        print("="*60)
    
    def save_to_txt(self, filename: str = None):
        """Save portfolio to a text file."""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"portfolio_{timestamp}.txt"
        
        total_value, stock_details = self.calculate_portfolio_value()
        
        with open(filename, 'w') as file:
            file.write("STOCK PORTFOLIO TRACKER\n")
            file.write("=" * 50 + "\n")
            file.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            if stock_details:
                file.write(f"{'Stock':<8} {'Quantity':<10} {'Price ($)':<12} {'Value ($)':<15}\n")
                file.write("-" * 50 + "\n")
                
                for stock in stock_details:
                    file.write(f"{stock['symbol']:<8} {stock['quantity']:<10} ${stock['price']:<11.2f} ${stock['value']:<14.2f}\n")
                
                file.write("-" * 50 + "\n")
                file.write(f"{'TOTAL PORTFOLIO VALUE':<30} ${total_value:<14.2f}\n")
            else:
                file.write("Portfolio is empty.\n")
        
        print(f"✅ Portfolio saved to {filename}")
    
    def save_to_csv(self, filename: str = None):
        """Save portfolio to a CSV file."""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"portfolio_{timestamp}.csv"
        
        total_value, stock_details = self.calculate_portfolio_value()
        
        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file)
            
            # Write header
            writer.writerow(['Stock', 'Quantity', 'Price ($)', 'Value ($)'])
            
            # Write stock data
            for stock in stock_details:
                writer.writerow([
                    stock['symbol'],
                    stock['quantity'],
                    f"{stock['price']:.2f}",
                    f"{stock['value']:.2f}"
                ])
            
            # Write total
            writer.writerow(['TOTAL', '', '', f"{total_value:.2f}"])
        
        print(f"✅ Portfolio saved to {filename}")
    
    def show_available_stocks(self):
        """Display available stocks and their prices."""
        print("\n📈 AVAILABLE STOCKS:")
        print("-" * 40)
        for symbol, price in self.stock_prices.items():
            print(f"{symbol:<8} ${price:>8.2f}")
        print("-" * 40)

def main():
    """Main function to run the Stock Portfolio Tracker."""
    tracker = StockPortfolioTracker()
    
    print("🚀 Welcome to Stock Portfolio Tracker!")
    print("=" * 50)
    
    while True:
        print("\n📋 MENU:")
        print("1. Add stock to portfolio")
        print("2. View portfolio")
        print("3. Show available stocks")
        print("4. Save portfolio to TXT file")
        print("5. Save portfolio to CSV file")
        print("6. Exit")
        
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == '1':
            print("\n📈 ADD STOCK TO PORTFOLIO")
            print("-" * 30)
            tracker.show_available_stocks()
            
            symbol = input("\nEnter stock symbol: ").strip()
            try:
                quantity = int(input("Enter quantity: ").strip())
                tracker.add_stock(symbol, quantity)
            except ValueError:
                print("❌ Please enter a valid number for quantity.")
        
        elif choice == '2':
            tracker.display_portfolio()
        
        elif choice == '3':
            tracker.show_available_stocks()
        
        elif choice == '4':
            if not tracker.portfolio:
                print("❌ Portfolio is empty. Add some stocks first.")
            else:
                filename = input("Enter filename (or press Enter for auto-generated): ").strip()
                tracker.save_to_txt(filename if filename else None)
        
        elif choice == '5':
            if not tracker.portfolio:
                print("❌ Portfolio is empty. Add some stocks first.")
            else:
                filename = input("Enter filename (or press Enter for auto-generated): ").strip()
                tracker.save_to_csv(filename if filename else None)
        
        elif choice == '6':
            print("\n👋 Thank you for using Stock Portfolio Tracker!")
            break
        
        else:
            print("❌ Invalid choice. Please enter 1-6.")

if __name__ == "__main__":
    main()
