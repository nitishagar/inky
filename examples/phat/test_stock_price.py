#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test script for stock price functionality
Tests the get_stock_price function without requiring Inky hardware
"""

import yfinance as yf


def get_stock_price(ticker="GDDY"):
    """Fetch current stock price and percentage change for given ticker"""
    stock_data = {}
    try:
        ticker_obj = yf.Ticker(ticker)
        info = ticker_obj.info

        current_price = info.get('currentPrice', info.get('regularMarketPrice', 0))
        previous_close = info.get('previousClose', 0)

        if current_price and previous_close:
            change = current_price - previous_close
            change_percent = (change / previous_close) * 100
            stock_data["price"] = current_price
            stock_data["change_percent"] = change_percent

    except Exception as e:
        print(f"Warning: Could not fetch stock price: {e}")
        stock_data["price"] = 0.0
        stock_data["change_percent"] = 0.0

    return stock_data


if __name__ == "__main__":
    print("Testing stock price functionality...")
    print("=" * 50)

    # Test fetching GDDY stock price
    stock_data = get_stock_price("GDDY")
    stock_price = stock_data.get("price", 0.0)
    stock_change_percent = stock_data.get("change_percent", 0.0)

    print(f"GoDaddy (GDDY) Stock Price: ${stock_price:.2f}")
    print(f"Change: {stock_change_percent:+.1f}%")
    print("=" * 50)

    # Test the display format that will be used
    display_text = "${:.2f} {:+.1f}%".format(stock_price, stock_change_percent)
    print(f"\nDisplay format test: {display_text}")

    # Verify we got valid data
    if stock_price > 0:
        print("\n✓ Stock price fetched successfully!")
        print("✓ yfinance is working correctly")
    else:
        print("\n✗ Failed to fetch stock price")
        print("  This might be due to market hours or API issues")

    print("\nTest complete!")
