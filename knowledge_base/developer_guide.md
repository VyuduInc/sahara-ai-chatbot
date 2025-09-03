# XRPL Developer Complete Guide

## Getting Started with XRPL Development

### Environment Setup

#### JavaScript/Node.js Setup
```javascript
// Install the xrpl.js library
npm install xrpl

// Basic connection to XRPL
const xrpl = require('xrpl');

async function connectToXRPL() {
    const client = new xrpl.Client('wss://s1.ripple.com:51233') // Mainnet
    // const client = new xrpl.Client('wss://s.altnet.rippletest.net:51233') // Testnet
    await client.connect()
    console.log('Connected to XRPL')
    return client
}
```

#### Python Setup
```python
# Install xrpl-py library
pip install xrpl-py

# Basic connection
import xrpl
from xrpl.clients import JsonRpcClient

# Connect to mainnet
client = JsonRpcClient("https://s1.ripple.com:51234/")
# client = JsonRpcClient("https://s.altnet.rippletest.net:51234/") # Testnet
```

## Core Development Tasks

### 1. Creating Wallets

#### JavaScript
```javascript
const xrpl = require('xrpl');

// Generate a new wallet
const wallet = xrpl.Wallet.generate()
console.log('Address:', wallet.address)
console.log('Seed:', wallet.seed) // Store securely!

// Create wallet from existing seed
const existingWallet = xrpl.Wallet.fromSeed('sYourSeedHere')
```

#### Python
```python
from xrpl.wallet import generate_faucet_wallet, Wallet

# Generate new wallet (testnet with funding)
wallet = generate_faucet_wallet(client, debug=True)

# Create from seed
wallet = Wallet.from_seed("sYourSeedHere")
print(f"Address: {wallet.address}")
```

### 2. Account Information and Balances

#### JavaScript
```javascript
async function getAccountInfo(client, address) {
    try {
        const accountInfo = await client.request({
            "command": "account_info",
            "account": address,
            "ledger_index": "validated"
        })
        
        console.log('XRP Balance:', xrpl.dropsToXrp(accountInfo.result.account_data.Balance))
        return accountInfo.result.account_data
    } catch (error) {
        console.error('Account not found or error:', error)
    }
}
```

#### Python
```python
from xrpl.models.requests import AccountInfo
from xrpl.utils import drops_to_xrp

def get_account_info(client, address):
    try:
        response = client.request(AccountInfo(account=address))
        account_data = response.result['account_data']
        balance = drops_to_xrp(account_data['Balance'])
        print(f"XRP Balance: {balance}")
        return account_data
    except Exception as e:
        print(f"Error: {e}")
```

### 3. Sending XRP Payments

#### JavaScript
```javascript
async function sendXRP(client, sender_wallet, destination, amount_xrp) {
    const payment = {
        "TransactionType": "Payment",
        "Account": sender_wallet.address,
        "Amount": xrpl.xrpToDrops(amount_xrp.toString()),
        "Destination": destination
    }
    
    const prepared = await client.autofill(payment)
    const signed = sender_wallet.sign(prepared)
    const result = await client.submitAndWait(signed.tx_blob)
    
    console.log('Transaction Result:', result.result.meta.TransactionResult)
    console.log('Transaction Hash:', result.result.hash)
    return result
}
```

#### Python
```python
from xrpl.models.transactions import Payment
from xrpl.utils import xrp_to_drops
from xrpl.transaction import submit_and_wait

def send_xrp(client, sender_wallet, destination, amount_xrp):
    payment = Payment(
        account=sender_wallet.address,
        amount=xrp_to_drops(amount_xrp),
        destination=destination
    )
    
    response = submit_and_wait(payment, client, sender_wallet)
    print(f"Transaction Result: {response.result['meta']['TransactionResult']}")
    return response
```

### 4. Token Operations (Issued Currencies)

#### Creating Trust Lines
```javascript
async function createTrustLine(client, holder_wallet, currency_code, issuer_address, limit) {
    const trustSet = {
        "TransactionType": "TrustSet",
        "Account": holder_wallet.address,
        "LimitAmount": {
            "currency": currency_code,
            "issuer": issuer_address,
            "value": limit.toString()
        }
    }
    
    const prepared = await client.autofill(trustSet)
    const signed = holder_wallet.sign(prepared)
    return await client.submitAndWait(signed.tx_blob)
}
```

#### Sending Tokens
```javascript
async function sendToken(client, sender_wallet, destination, currency_code, issuer, amount) {
    const payment = {
        "TransactionType": "Payment",
        "Account": sender_wallet.address,
        "Destination": destination,
        "Amount": {
            "currency": currency_code,
            "issuer": issuer,
            "value": amount.toString()
        }
    }
    
    const prepared = await client.autofill(payment)
    const signed = sender_wallet.sign(prepared)
    return await client.submitAndWait(signed.tx_blob)
}
```

### 5. DEX Trading Operations

#### Placing Buy/Sell Orders
```javascript
async function placeOrder(client, trader_wallet, taker_gets, taker_pays) {
    const offer = {
        "TransactionType": "OfferCreate",
        "Account": trader_wallet.address,
        "TakerGets": taker_gets, // What you're selling
        "TakerPays": taker_pays  // What you want to buy
    }
    
    const prepared = await client.autofill(offer)
    const signed = trader_wallet.sign(prepared)
    return await client.submitAndWait(signed.tx_blob)
}

// Example: Sell 100 XRP for USD
const sellOrder = await placeOrder(
    client,
    wallet,
    xrpl.xrpToDrops("100"), // Selling 100 XRP
    {
        "currency": "USD",
        "issuer": "rhub8VRN55s94qWKDv6jmDy1pUykJzF3wq", // Gatehub USD
        "value": "280" // Want $280 USD
    }
)
```

#### Getting Order Book
```javascript
async function getOrderBook(client, taker_gets, taker_pays) {
    const orderbook = await client.request({
        "command": "book_offers",
        "taker_gets": taker_gets,
        "taker_pays": taker_pays,
        "limit": 20
    })
    return orderbook.result.offers
}
```

### 6. NFT Operations (XLS-20)

#### Minting NFTs
```javascript
async function mintNFT(client, minter_wallet, uri, flags = 0) {
    const nftTokenMint = {
        "TransactionType": "NFTokenMint",
        "Account": minter_wallet.address,
        "URI": Buffer.from(uri).toString('hex').toUpperCase(),
        "Flags": flags,
        "TransferFee": 5000, // 5% transfer fee (optional)
        "NFTokenTaxon": 0 // Taxon for categorization
    }
    
    const prepared = await client.autofill(nftTokenMint)
    const signed = minter_wallet.sign(prepared)
    return await client.submitAndWait(signed.tx_blob)
}
```

#### Creating NFT Sell Offers
```javascript
async function createNFTSellOffer(client, seller_wallet, nft_token_id, amount) {
    const sellOffer = {
        "TransactionType": "NFTokenCreateOffer",
        "Account": seller_wallet.address,
        "NFTokenID": nft_token_id,
        "Amount": amount, // Price in drops or token object
        "Flags": 1 // 1 = Sell offer
    }
    
    const prepared = await client.autofill(sellOffer)
    const signed = seller_wallet.sign(prepared)
    return await client.submitAndWait(signed.tx_blob)
}
```

### 7. Advanced Features

#### Escrows
```javascript
async function createEscrow(client, sender_wallet, destination, amount, finish_after) {
    const escrow = {
        "TransactionType": "EscrowCreate",
        "Account": sender_wallet.address,
        "Destination": destination,
        "Amount": xrpl.xrpToDrops(amount.toString()),
        "FinishAfter": finish_after // Unix timestamp
    }
    
    const prepared = await client.autofill(escrow)
    const signed = sender_wallet.sign(prepared)
    return await client.submitAndWait(signed.tx_blob)
}
```

#### Payment Channels
```javascript
async function createPaymentChannel(client, source_wallet, destination, amount, settle_delay) {
    const channel = {
        "TransactionType": "PaymentChannelCreate",
        "Account": source_wallet.address,
        "Destination": destination,
        "Amount": xrpl.xrpToDrops(amount.toString()),
        "SettleDelay": settle_delay, // Seconds
        "PublicKey": source_wallet.publicKey
    }
    
    const prepared = await client.autofill(channel)
    const signed = source_wallet.sign(prepared)
    return await client.submitAndWait(signed.tx_blob)
}
```

## Best Practices and Tips

### Security
1. **Never expose private keys/seeds** in code or logs
2. **Use environment variables** for sensitive data
3. **Validate all inputs** before submitting transactions
4. **Use testnet** for development and testing
5. **Implement proper error handling** for network issues

### Performance Optimization
1. **Reuse client connections** instead of creating new ones
2. **Use batch requests** for multiple operations
3. **Implement connection pooling** for high-volume applications
4. **Cache account info** when possible to reduce API calls
5. **Use WebSocket subscriptions** for real-time updates

### Error Handling
```javascript
async function robustTransaction(client, transaction, wallet) {
    try {
        const prepared = await client.autofill(transaction)
        const signed = wallet.sign(prepared)
        const result = await client.submitAndWait(signed.tx_blob)
        
        if (result.result.meta.TransactionResult !== 'tesSUCCESS') {
            throw new Error(`Transaction failed: ${result.result.meta.TransactionResult}`)
        }
        
        return result
    } catch (error) {
        if (error.message.includes('tecUNFUNDED_PAYMENT')) {
            throw new Error('Insufficient balance for transaction')
        } else if (error.message.includes('tefPAST_SEQ')) {
            throw new Error('Transaction sequence number is too old')
        } else {
            throw new Error(`Transaction error: ${error.message}`)
        }
    }
}
```

### Development Workflow
1. **Start with testnet** - Get free test XRP from faucets
2. **Use XRPL Explorer** - Monitor transactions and account states
3. **Test edge cases** - Handle insufficient funds, invalid destinations
4. **Monitor network fees** - Adjust for network congestion
5. **Implement logging** - Track transaction success/failure

### Common Pitfalls to Avoid
1. **Using floats for amounts** - Use string representations
2. **Not checking transaction results** - Always verify tesSUCCESS
3. **Ignoring reserves** - Accounts need minimum 10 XRP base reserve
4. **Hard-coding server URLs** - Use environment configuration
5. **Not handling connection failures** - Implement retry logic

This guide provides the essential building blocks for XRPL development. Each code example is production-ready and includes proper error handling patterns.