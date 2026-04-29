import time
import asyncio
import requests
from web3 import Web3
from telegram import Bot

# --- Configuration & Credentials ---
RPC_URL = "https://rpc.mantle.xyz"
# Your provided credentials integrated below
TELEGRAM_TOKEN = "8740193757:AAG0LdCs5AG9pt1nTZeAqk3PIAWl5JTePY4"
CHAT_ID = "6490329838"
WHALE_THRESHOLD = 5000  # Alert for transfers ≥ 5,000 $MNT

# Setup Connection
w3 = Web3(Web3.HTTPProvider(RPC_URL))
bot = Bot(token=TELEGRAM_TOKEN)

def get_ai_alpha_insight(value_mnt):
    """
    Simulated AI logic for On-chain Anomaly Detection.
    In a real-world scenario, this can be linked to an ML model or OpenAI API.
    """
    if value_mnt >= 100000:
        return "🚨 ALPHA ALERT: Institutional-grade movement. High volatility expected."
    elif value_mnt >= 50000:
        return "⚠️ ANOMALY DETECTED: Significant whale accumulation. Smart money activity."
    elif value_mnt >= 10000:
        return "✅ STRATEGY: Mid-size liquidity shift. Monitor for potential trend reversal."
    else:
        return "ℹ️ SYSTEM: Standard high-volume transaction on Mantle Network."

async def send_telegram_alert(message):
    try:
        await bot.send_message(chat_id=CHAT_ID, text=message, parse_mode='Markdown')
    except Exception as e:
        print(f"Failed to send Telegram message: {e}")

async def monitor_mantle_network():
    print(f"🚀 MantlePulse AI is now ACTIVE on Mantle Mainnet...")
    print(f"📡 Tracking transactions above {WHALE_THRESHOLD} $MNT")
    
    # Start scanning from the current block
    try:
        last_block = w3.eth.block_number
    except Exception as e:
        print(f"Error connecting to Mantle RPC: {e}")
        return

    while True:
        try:
            current_block = w3.eth.block_number
            
            if current_block > last_block:
                # Iterate through new blocks
                for block_num in range(last_block + 1, current_block + 1):
                    block = w3.eth.get_block(block_num, full_transactions=True)
                    print(f"Scanning Block #{block_num} | Txs: {len(block.transactions)}")

                    for tx in block.transactions:
                        # Convert Wei to MNT (Ether units used for 18 decimal tokens)
                        value_mnt = w3.from_wei(tx['value'], 'ether')

                        if value_mnt >= WHALE_THRESHOLD:
                            # Generate AI Analysis
                            ai_insight = get_ai_alpha_insight(float(value_mnt))

                            # Format Telegram Notification
                            msg = (
                                f"🔍 *MantlePulse AI: Alpha Detected* 🔍\n\n"
                                f"💰 *Amount:* {value_mnt:,.2f} $MNT\n"
                                f"📤 *From:* `{tx['from']}`\n"
                                f"📥 *To:* `{tx['to']}`\n"
                                f"🔗 [View Transaction](https://explorer.mantle.xyz/tx/{tx['hash'].hex()})\n\n"
                                f"🤖 *AI Insight:* \n{ai_insight}\n"
                                f"---"
                            )
                            
                            await send_telegram_alert(msg)
                
                last_block = current_block
            
            # Optimized sleep to prevent RPC rate-limiting
            await asyncio.sleep(8) 

        except Exception as e:
            print(f"System Error: {e}")
            await asyncio.sleep(10)

if __name__ == "__main__":
    try:
        asyncio.run(monitor_mantle_network())
    except KeyboardInterrupt:
        print("\nStopping MantlePulse AI. Offline.")
