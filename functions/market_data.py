"""
XRP Market Data Functions
For integration with DigitalOcean Gradient AI Platform
Uses CoinGecko API for real-time market data
"""

import requests
import json
import time
from typing import Dict, List, Optional, Any

# CoinGecko API Configuration
COINGECKO_BASE_URL = "https://api.coingecko.com/api/v3"
XRP_COIN_ID = "ripple"

def get_xrp_price() -> Dict[str, Any]:
    """Get current XRP price and basic market data"""
    try:
        url = f"{COINGECKO_BASE_URL}/simple/price"
        params = {
            "ids": XRP_COIN_ID,
            "vs_currencies": "usd,btc,eth",
            "include_market_cap": "true",
            "include_24hr_vol": "true",
            "include_24hr_change": "true",
            "include_last_updated_at": "true"
        }
        
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        
        if response.status_code == 200 and XRP_COIN_ID in data:
            xrp_data = data[XRP_COIN_ID]
            
            price_data = {
                "price_usd": xrp_data.get("usd", 0),
                "price_btc": xrp_data.get("btc", 0),
                "price_eth": xrp_data.get("eth", 0),
                "market_cap_usd": xrp_data.get("usd_market_cap", 0),
                "volume_24h_usd": xrp_data.get("usd_24h_vol", 0),
                "change_24h_percent": xrp_data.get("usd_24h_change", 0),
                "last_updated": xrp_data.get("last_updated_at", int(time.time()))
            }
            
            return {
                "status": "success",
                "data": price_data,
                "timestamp": int(time.time()),
                "source": "CoinGecko API"
            }
        else:
            return {
                "status": "error",
                "message": "Failed to fetch XRP price data",
                "timestamp": int(time.time())
            }
            
    except Exception as e:
        return {
            "status": "error",
            "message": f"Error fetching price data: {str(e)}",
            "timestamp": int(time.time())
        }

def get_detailed_market_data() -> Dict[str, Any]:
    """Get comprehensive XRP market statistics"""
    try:
        url = f"{COINGECKO_BASE_URL}/coins/{XRP_COIN_ID}"
        params = {
            "localization": "false",
            "tickers": "false",
            "market_data": "true",
            "community_data": "false",
            "developer_data": "false",
            "sparkline": "false"
        }
        
        response = requests.get(url, params=params, timeout=15)
        data = response.json()
        
        if response.status_code == 200 and "market_data" in data:
            market_data = data["market_data"]
            
            detailed_data = {
                "current_price": {
                    "usd": market_data["current_price"].get("usd", 0),
                    "btc": market_data["current_price"].get("btc", 0),
                    "eur": market_data["current_price"].get("eur", 0)
                },
                "market_cap": {
                    "usd": market_data["market_cap"].get("usd", 0),
                    "rank": market_data.get("market_cap_rank", 0)
                },
                "trading_volume": {
                    "24h_usd": market_data["total_volume"].get("usd", 0),
                    "24h_btc": market_data["total_volume"].get("btc", 0)
                },
                "price_changes": {
                    "24h_percent": market_data.get("price_change_percentage_24h", 0),
                    "7d_percent": market_data.get("price_change_percentage_7d", 0),
                    "30d_percent": market_data.get("price_change_percentage_30d", 0),
                    "1y_percent": market_data.get("price_change_percentage_1y", 0)
                },
                "supply_info": {
                    "circulating_supply": market_data.get("circulating_supply", 0),
                    "total_supply": market_data.get("total_supply", 100000000000),
                    "max_supply": market_data.get("max_supply", 100000000000)
                },
                "price_extremes": {
                    "all_time_high": {
                        "usd": market_data["ath"].get("usd", 0),
                        "date": market_data["ath_date"].get("usd", "N/A")[:10] if market_data["ath_date"].get("usd") else "N/A"
                    },
                    "all_time_low": {
                        "usd": market_data["atl"].get("usd", 0),
                        "date": market_data["atl_date"].get("usd", "N/A")[:10] if market_data["atl_date"].get("usd") else "N/A"
                    }
                },
                "last_updated": data.get("last_updated", "N/A")
            }
            
            return {
                "status": "success",
                "data": detailed_data,
                "timestamp": int(time.time()),
                "source": "CoinGecko API"
            }
        else:
            return {
                "status": "error",
                "message": "Failed to fetch detailed market data",
                "timestamp": int(time.time())
            }
            
    except Exception as e:
        return {
            "status": "error",
            "message": f"Error fetching detailed market data: {str(e)}",
            "timestamp": int(time.time())
        }

def get_market_trending() -> Dict[str, Any]:
    """Get XRP market sentiment and trending information"""
    try:
        # Get trending coins to see if XRP is trending
        trending_url = f"{COINGECKO_BASE_URL}/search/trending"
        trending_response = requests.get(trending_url, timeout=10)
        
        # Get global crypto market data for context
        global_url = f"{COINGECKO_BASE_URL}/global"
        global_response = requests.get(global_url, timeout=10)
        
        trending_data = {}
        global_data = {}
        
        if trending_response.status_code == 200:
            trending_json = trending_response.json()
            trending_coins = trending_json.get("coins", [])
            
            # Check if XRP is in trending
            xrp_trending = any(coin.get("item", {}).get("id") == XRP_COIN_ID for coin in trending_coins)
            trending_data = {
                "xrp_trending": xrp_trending,
                "trending_coins": [coin.get("item", {}).get("name", "N/A") for coin in trending_coins[:5]]
            }
        
        if global_response.status_code == 200:
            global_json = global_response.json()
            global_info = global_json.get("data", {})
            
            global_data = {
                "total_market_cap_usd": global_info.get("total_market_cap", {}).get("usd", 0),
                "total_volume_24h_usd": global_info.get("total_volume", {}).get("usd", 0),
                "bitcoin_dominance": global_info.get("market_cap_percentage", {}).get("btc", 0),
                "active_cryptocurrencies": global_info.get("active_cryptocurrencies", 0)
            }
        
        market_sentiment = {
            "trending_status": trending_data,
            "global_market": global_data
        }
        
        return {
            "status": "success",
            "data": market_sentiment,
            "timestamp": int(time.time()),
            "source": "CoinGecko API"
        }
        
    except Exception as e:
        return {
            "status": "error",
            "message": f"Error fetching market trending data: {str(e)}",
            "timestamp": int(time.time())
        }

def get_exchange_data() -> Dict[str, Any]:
    """Get XRP trading data across major exchanges"""
    try:
        url = f"{COINGECKO_BASE_URL}/coins/{XRP_COIN_ID}/tickers"
        params = {
            "include_exchange_logo": "false",
            "page": 1,
            "depth": "true"
        }
        
        response = requests.get(url, params=params, timeout=15)
        data = response.json()
        
        if response.status_code == 200 and "tickers" in data:
            tickers = data["tickers"]
            
            # Get top exchanges by volume
            top_exchanges = []
            total_volume = 0
            
            for ticker in tickers[:10]:  # Top 10 by volume
                exchange_data = {
                    "exchange": ticker.get("market", {}).get("name", "Unknown"),
                    "trading_pair": ticker.get("base", "") + "/" + ticker.get("target", ""),
                    "volume_24h_usd": ticker.get("converted_volume", {}).get("usd", 0),
                    "price_usd": ticker.get("converted_last", {}).get("usd", 0),
                    "bid_ask_spread": ticker.get("bid_ask_spread_percentage", 0),
                    "trust_score": ticker.get("trust_score", "N/A")
                }
                top_exchanges.append(exchange_data)
                total_volume += exchange_data["volume_24h_usd"]
            
            exchange_summary = {
                "top_exchanges": top_exchanges,
                "total_volume_tracked": total_volume,
                "number_of_exchanges": len(tickers),
                "most_liquid_pair": top_exchanges[0]["trading_pair"] if top_exchanges else "N/A"
            }
            
            return {
                "status": "success",
                "data": exchange_summary,
                "timestamp": int(time.time()),
                "source": "CoinGecko API"
            }
        else:
            return {
                "status": "error",
                "message": "Failed to fetch exchange data",
                "timestamp": int(time.time())
            }
            
    except Exception as e:
        return {
            "status": "error",
            "message": f"Error fetching exchange data: {str(e)}",
            "timestamp": int(time.time())
        }

def get_complete_market_summary() -> str:
    """Get formatted market summary for AI agent responses"""
    try:
        price_data = get_xrp_price()
        detailed_data = get_detailed_market_data()
        
        if price_data["status"] == "success" and detailed_data["status"] == "success":
            price = price_data["data"]
            details = detailed_data["data"]
            
            # Format large numbers
            def format_large_number(num):
                if num >= 1e9:
                    return f"${num/1e9:.2f}B"
                elif num >= 1e6:
                    return f"${num/1e6:.2f}M"
                elif num >= 1e3:
                    return f"${num/1e3:.2f}K"
                else:
                    return f"${num:.2f}"
            
            market_summary = f"""
💰 XRP Market Data (Live)

Price Information:
• Current Price: ${price['price_usd']:.4f} USD
• BTC Pair: {price['price_btc']:.8f} BTC
• 24h Change: {price['change_24h_percent']:+.2f}%

Market Statistics:
• Market Cap: {format_large_number(price['market_cap_usd'])} (Rank #{details['market_cap']['rank']})
• 24h Volume: {format_large_number(price['volume_24h_usd'])}
• Circulating Supply: {details['supply_info']['circulating_supply']:,.0f} XRP
• Total Supply: {details['supply_info']['total_supply']:,.0f} XRP

Price Performance:
• 7 Days: {details['price_changes']['7d_percent']:+.2f}%
• 30 Days: {details['price_changes']['30d_percent']:+.2f}%
• 1 Year: {details['price_changes']['1y_percent']:+.2f}%

Price Extremes:
• All-Time High: ${details['price_extremes']['all_time_high']['usd']:.4f} ({details['price_extremes']['all_time_high']['date']})
• All-Time Low: ${details['price_extremes']['all_time_low']['usd']:.6f} ({details['price_extremes']['all_time_low']['date']})

Data as of: {time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime())}
            """.strip()
            
            return market_summary
        else:
            error_msg = price_data.get('message', '') or detailed_data.get('message', '')
            return f"⚠️ Unable to fetch current market data: {error_msg}"
            
    except Exception as e:
        return f"❌ Error retrieving market data: {str(e)}"

# Test function
if __name__ == "__main__":
    print("Testing XRP Market Data Functions...")
    print("\n1. Basic Price Data:")
    print(json.dumps(get_xrp_price(), indent=2))
    
    print("\n2. Detailed Market Data:")
    print(json.dumps(get_detailed_market_data(), indent=2))
    
    print("\n3. Market Summary:")
    print(get_complete_market_summary())