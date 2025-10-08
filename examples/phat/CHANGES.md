# Weather-phat.py Modifications Summary

## Overview
Modified `weather-phat.py` to work with black and white Inky display and replaced wind speed with GoDaddy stock price information.

## Changes Implemented

### 1. Added Stock Price Functionality
- **Import added** (line 10): `import yfinance as yf`
- **New function** (lines 92-114): `get_stock_price(ticker="GDDY")`
  - Fetches current stock price and percentage change
  - Handles errors gracefully with default values (0.0)
  - Uses yfinance library (no API key required)

### 2. Removed RED Color Usage
All instances of `inky_display.RED` have been replaced with `BLACK` for B&W compatibility:
- **Line 117**: `create_mask()` function parameter - removed RED from default mask
- **Line 207**: Temperature display - changed from conditional RED to BLACK
- **Line 217**: Error icon display - changed from RED to BLACK

### 3. Updated Display Logic
- **Lines 159-162**: Replaced `windspeed` variable with `stock_price` and `stock_change_percent`
- **Lines 165-171**: Updated data fetching to call `get_stock_price()` instead of using wind speed
- **Lines 209-210**: Changed display from wind speed to stock price:
  - Label changed from "W" to "$"
  - Format changed from "Xkmh" to "$XXX.XX ±X.X%"

## Display Format

The modified display now shows:
```
DD/MM HH:MM          (Date/time)
T  XX°C              (Temperature in black)
$  $XXX.XX ±X.X%     (Stock price and % change)
[Weather Icon]       (Weather icon)
```

## Installation Requirements

### New Dependency
```bash
pip3 install yfinance
```

### No API Key Required
yfinance works without registration or API keys. Stock data has ~15-20 minute delay, which is acceptable for this display use case.

## Testing

A test script has been created at `test_stock_price.py` to verify stock price fetching without requiring Inky hardware.

### Test Results
```
GoDaddy (GDDY) Stock Price: $135.27
Change: -1.4%
Display format test: $135.27 -1.4%
✓ Stock price fetched successfully!
✓ yfinance is working correctly
```

## Verification

1. ✓ Python syntax check passed
2. ✓ Stock price API working correctly
3. ✓ All RED color references removed
4. ✓ Display format matches requirements

## Usage

Run the modified script the same way as before:
```bash
cd examples/phat
python3 weather-phat.py
```

The script will:
1. Fetch weather data for Sheffield, GB
2. Fetch GoDaddy (GDDY) stock price
3. Display both on the Inky pHAT in black and white

## Notes

- Stock market hours: Data is available during US market hours (9:30 AM - 4:00 PM ET, Mon-Fri)
- Outside market hours, the script shows the last closing price
- If stock fetch fails, displays "$0.00 +0.0%"
- Temperature warning feature removed (previously used RED color)
- All other weather functionality remains unchanged
