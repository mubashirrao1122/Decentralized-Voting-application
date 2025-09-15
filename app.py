# Streamlit Voting UI with Modern CSS

import streamlit as st
import random
import hashlib
import time
import json
from blockchain import Blockchain, VoteTransaction
from smart_contract import VotingSmartContract


def hash_id(user_id: str) -> str:
	return hashlib.sha256(user_id.encode()).hexdigest()


# Modern CSS Styling
st.set_page_config(
	page_title="Blockchain Voting System", 
	page_icon="🗳️", 
	layout="wide",
	initial_sidebar_state="expanded"
)

# Custom CSS for modern styling
st.markdown("""
<style>
	/* Import modern fonts */
	@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');
	
	/* Global styles */
	.stApp {
		background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
		font-family: 'Inter', sans-serif;
	}
	
	/* Main content area */
	.main .block-container {
		padding-top: 2rem;
		padding-bottom: 2rem;
		background: rgba(255, 255, 255, 0.95);
		border-radius: 20px;
		backdrop-filter: blur(10px);
		box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
		margin: 1rem;
	}
	
	/* Title styling */
	h1 {
		background: linear-gradient(45deg, #667eea, #764ba2);
		-webkit-background-clip: text;
		-webkit-text-fill-color: transparent;
		text-align: center;
		font-weight: 700;
		font-size: 3rem !important;
		margin-bottom: 2rem;
		text-shadow: 0 2px 4px rgba(0,0,0,0.1);
	}
	
	/* Sidebar styling */
	.css-1d391kg {
		background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
	}
	
	.sidebar .sidebar-content {
		background: transparent;
		color: white;
	}
	
	/* Form styling */
	.stForm {
		background: rgba(255, 255, 255, 0.1);
		padding: 1.5rem;
		border-radius: 15px;
		border: 1px solid rgba(255, 255, 255, 0.2);
		backdrop-filter: blur(10px);
	}
	
	/* Input fields */
	.stTextInput > div > div > input,
	.stNumberInput > div > div > input,
	.stSelectbox > div > div > select {
		background: rgba(255, 255, 255, 0.9) !important;
		border: 2px solid rgba(102, 126, 234, 0.3) !important;
		border-radius: 10px !important;
		color: #333 !important;
		font-weight: 500;
		transition: all 0.3s ease;
	}
	
	.stTextInput > div > div > input:focus,
	.stNumberInput > div > div > input:focus,
	.stSelectbox > div > div > select:focus {
		border-color: #667eea !important;
		box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1) !important;
	}
	
	/* Buttons */
	.stButton > button {
		background: linear-gradient(45deg, #667eea, #764ba2) !important;
		color: white !important;
		border: none !important;
		border-radius: 25px !important;
		padding: 0.75rem 2rem !important;
		font-weight: 600 !important;
		font-size: 1rem !important;
		transition: all 0.3s ease !important;
		box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3) !important;
	}
	
	.stButton > button:hover {
		transform: translateY(-2px) !important;
		box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4) !important;
	}
	
	.stFormSubmitButton > button {
		background: linear-gradient(45deg, #4CAF50, #45a049) !important;
		width: 100% !important;
	}
	
	/* Download button */
	.stDownloadButton > button {
		background: linear-gradient(45deg, #FF6B6B, #FF8E53) !important;
		color: white !important;
		border-radius: 25px !important;
		font-weight: 600 !important;
	}
	
	/* Cards and containers */
	.stExpander {
		background: rgba(255, 255, 255, 0.05) !important;
		border-radius: 15px !important;
		border: 1px solid rgba(255, 255, 255, 0.1) !important;
		margin-bottom: 1rem !important;
	}
	
	/* Metrics */
	[data-testid="metric-container"] {
		background: linear-gradient(45deg, rgba(255,255,255,0.1), rgba(255,255,255,0.05));
		border: 1px solid rgba(102, 126, 234, 0.2);
		padding: 1rem;
		border-radius: 15px;
		backdrop-filter: blur(10px);
	}
	
	/* Tables */
	.stDataFrame {
		background: rgba(255, 255, 255, 0.95) !important;
		border-radius: 10px !important;
		overflow: hidden !important;
		box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1) !important;
	}
	
	/* Chart styling */
	.stBarChart {
		background: rgba(255, 255, 255, 0.95) !important;
		border-radius: 15px !important;
		padding: 1rem !important;
	}
	
	/* Success/Error messages */
	.stSuccess {
		background: linear-gradient(45deg, #4CAF50, #45a049) !important;
		color: white !important;
		border-radius: 10px !important;
		font-weight: 500 !important;
	}
	
	.stError {
		background: linear-gradient(45deg, #f44336, #d32f2f) !important;
		color: white !important;
		border-radius: 10px !important;
		font-weight: 500 !important;
	}
	
	/* Headers and subheaders */
	h2, h3 {
		color: #333 !important;
		font-weight: 600 !important;
		margin-bottom: 1rem !important;
	}
	
	/* Code blocks */
	code {
		font-family: 'JetBrains Mono', monospace !important;
		background: rgba(102, 126, 234, 0.1) !important;
		padding: 0.2rem 0.4rem !important;
		border-radius: 6px !important;
		color: #667eea !important;
	}
	
	/* Sidebar text */
	.sidebar .sidebar-content .stMarkdown {
		color: white !important;
	}
	
	/* Hide Streamlit branding */
	#MainMenu {visibility: hidden;}
	footer {visibility: hidden;}
	header {visibility: hidden;}
	
	/* Animation for containers */
	@keyframes slideIn {
		from { opacity: 0; transform: translateY(20px); }
		to { opacity: 1; transform: translateY(0); }
	}
	
	.main .block-container {
		animation: slideIn 0.6s ease-out;
	}
</style>
""", unsafe_allow_html=True)

# Modern title with icons
st.markdown("""
<div style="text-align: center; margin-bottom: 2rem;">
	<h1>�️ Blockchain Voting System</h1>
	<p style="font-size: 1.2rem; color: #666; font-weight: 500;">
		Secure • Transparent • Decentralized with Proof-of-Stake
	</p>
</div>
""", unsafe_allow_html=True)

# Delegates
DELEGATES = [f"D{i}" for i in range(1, 6)]


def make_users(n=100, seed=42):
	random.seed(seed)
	users = {}
	for i in range(1, n + 1):
		uid = f"user{i}"
		age = random.randint(16, 70)
		users[hash_id(uid)] = age
	return users


users_map = make_users(100)

# Initialize session state
if 'contract' not in st.session_state:
	st.session_state.contract = VotingSmartContract(users_map)
if 'blockchain' not in st.session_state:
	st.session_state.blockchain = Blockchain(st.session_state.contract)

contract = st.session_state.contract
blockchain = st.session_state.blockchain


# Sidebar: Modern vote form
st.sidebar.markdown("""
<div style="text-align: center; padding: 1rem 0;">
	<h2 style="color: white; margin-bottom: 0.5rem;">🗳️ Cast Your Vote</h2>
	<p style="color: rgba(255,255,255,0.8); font-size: 0.9rem;">
		Select your delegate securely
	</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar.expander("📝 Voting Form", expanded=True):
	st.markdown("""
	<div style="color: white; margin-bottom: 1rem;">
		<p>🔒 Your identity will be hashed for privacy</p>
		<p>👥 Choose from 5 available delegates</p>
	</div>
	""", unsafe_allow_html=True)
	
	with st.form(key='vote_form'):
		user_id = st.text_input("👤 User ID", placeholder="e.g. user1", help="Enter your unique user identifier")
		age_input = st.number_input("🎂 Age", min_value=0, max_value=150, value=18, help="Must be 18 or older to vote")
		delegate_choice = st.selectbox("🏛️ Choose Delegate", DELEGATES, help="Select one of the 5 available delegates")
		
		col1, col2 = st.columns(2)
		with col1:
			submit = st.form_submit_button("🚀 Submit Vote", use_container_width=True)
		with col2:
			if st.form_submit_button("ℹ️ Help", use_container_width=True):
				st.info("Enter your user ID (like 'user1'), your age, and select a delegate to vote for.")

	if submit:
		if not user_id:
			st.error("❌ Please enter a user ID")
		else:
			vh = hash_id(user_id)
			contract.eligible_users[vh] = age_input
			if not contract.can_vote(vh, delegate_choice):
				age_known = contract.eligible_users.get(vh, None)
				if age_known is None or age_known < 18:
					st.error("🚫 Voter must be 18 or older to participate")
				elif vh in contract.voted:
					st.error("⚠️ You have already cast your vote")
				elif delegate_choice not in DELEGATES:
					st.error("❌ Invalid delegate selected")
				else:
					st.error("❌ Vote rejected by smart contract rules")
			else:
				tx = VoteTransaction(vh, delegate_choice)
				try:
					blockchain.add_block([tx])
					st.success(f"✅ Vote successfully cast for {delegate_choice}!")
					st.balloons()
				except Exception as e:
					st.error(f"❌ Error: {str(e)}")

	st.markdown("---")
	
	# Simulation Section
	st.sidebar.markdown("""
	<div style="text-align: center; margin: 1rem 0;">
		<h3 style="color: white;">🎯 Simulation Controls</h3>
	</div>
	""", unsafe_allow_html=True)
	
	with st.sidebar.expander("🎲 Bulk Vote Simulation", expanded=False):
		st.markdown("Simulate multiple votes at once for testing")
		simulate_n = st.number_input("Number of votes to simulate", min_value=0, max_value=100, value=5)
		
		col1, col2 = st.columns(2)
		with col1:
			if st.button("🚀 Run Simulation", use_container_width=True):
				if simulate_n > 0:
					eligible_hashes = list(contract.get_eligible_nonvoted())
					random.shuffle(eligible_hashes)
					to_vote = eligible_hashes[:simulate_n]
					added = 0
					with st.spinner("Simulating votes..."):
						for vh in to_vote:
							dlg = random.choice(DELEGATES)
							tx = VoteTransaction(vh, dlg)
							try:
								blockchain.add_block([tx])
								added += 1
							except Exception:
								continue
					st.success(f"✅ Successfully simulated {added} votes!")
					if added > 0:
						st.balloons()
				else:
					st.warning("⚠️ Please enter a number greater than 0")
					
		with col2:
			if st.button("🔄 Reset System", use_container_width=True):
				st.session_state.contract = VotingSmartContract(users_map)
				st.session_state.blockchain = Blockchain(st.session_state.contract)
				st.success("✅ System reset successfully!")
				st.experimental_rerun()
	
	# Export Section
	st.sidebar.markdown("""
	<div style="text-align: center; margin: 1rem 0;">
		<h3 style="color: white;">📊 Data Export</h3>
	</div>
	""", unsafe_allow_html=True)
	
	with st.sidebar.expander("💾 Download Blockchain", expanded=False):
		st.markdown("Export the complete blockchain as JSON")
		export_data = []
		for b in blockchain.chain:
			export_data.append({
				'index': b.index,
				'timestamp': b.timestamp,
				'previous_hash': b.previous_hash,
				'hash': b.hash,
				'validator': b.validator,
				'transactions': [t.to_dict() for t in b.transactions]
			})
		
		st.download_button(
			"📥 Download JSON",
			json.dumps(export_data, indent=2),
			file_name=f'blockchain_{int(time.time())}.json',
			mime='application/json',
			use_container_width=True
		)


# Main dashboard with modern layout
st.markdown("""
<div style="background: linear-gradient(45deg, rgba(102, 126, 234, 0.1), rgba(118, 75, 162, 0.1)); 
     padding: 2rem; border-radius: 15px; margin: 2rem 0; border: 1px solid rgba(102, 126, 234, 0.2);">
	<h3 style="text-align: center; color: #333; margin-bottom: 1rem;">
		📋 How to Use This System
	</h3>
	<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem;">
		<div style="text-align: center; padding: 1rem;">
			<div style="font-size: 2rem; margin-bottom: 0.5rem;">1️⃣</div>
			<strong>Enter Your ID</strong><br>
			<small>Use format like 'user1' to 'user100'</small>
		</div>
		<div style="text-align: center; padding: 1rem;">
			<div style="font-size: 2rem; margin-bottom: 0.5rem;">2️⃣</div>
			<strong>Verify Age</strong><br>
			<small>Must be 18+ to participate</small>
		</div>
		<div style="text-align: center; padding: 1rem;">
			<div style="font-size: 2rem; margin-bottom: 0.5rem;">3️⃣</div>
			<strong>Choose Delegate</strong><br>
			<small>Select from D1 to D5</small>
		</div>
		<div style="text-align: center; padding: 1rem;">
			<div style="font-size: 2rem; margin-bottom: 0.5rem;">4️⃣</div>
			<strong>Submit Vote</strong><br>
			<small>Secured by blockchain</small>
		</div>
	</div>
</div>
""", unsafe_allow_html=True)

# Statistics dashboard
col1, col2, col3, col4 = st.columns(4)

with col1:
	st.metric(
		label="🗳️ Total Votes Cast", 
		value=len(contract.get_voted()),
		delta=f"of {len(contract.eligible_users)} eligible"
	)

with col2:
	st.metric(
		label="🧱 Blockchain Length", 
		value=len(blockchain.chain),
		delta="blocks created"
	)

with col3:
	eligible_voters = len(contract.get_eligible_nonvoted())
	st.metric(
		label="👥 Available Validators", 
		value=eligible_voters,
		delta="eligible for PoS selection"
	)

with col4:
	turnout = (len(contract.get_voted()) / len(contract.eligible_users)) * 100 if contract.eligible_users else 0
	st.metric(
		label="📊 Voter Turnout", 
		value=f"{turnout:.1f}%",
		delta="participation rate"
	)

st.markdown("---")

# Create tabs for better organization
tab1, tab2, tab3, tab4 = st.tabs(["🧱 Blockchain Explorer", "📊 Vote Analytics", "👤 Voter Lookup", "🏛️ Validator History"])

with tab1:
	st.subheader("🔍 Blockchain Explorer")
	col_left, col_right = st.columns([2, 1])
	
	with col_left:
		st.markdown(f"**Total Blocks:** `{len(blockchain.chain)}`")
		
		for i, block in enumerate(reversed(blockchain.chain[-10:])):  # Show last 10 blocks
			with st.expander(f"Block #{block.index} - Validator: {block.validator} {'🆕' if i == 0 else ''}", expanded=(i == 0)):
				col_a, col_b = st.columns(2)
				with col_a:
					st.markdown(f"**⏰ Timestamp:** `{time.ctime(block.timestamp)}`")
					st.markdown(f"**🔗 Previous Hash:** `{block.previous_hash[:16]}...`")
				with col_b:
					st.markdown(f"**🆔 Block Hash:** `{block.hash[:16]}...`")
					st.markdown(f"**📝 Transactions:** `{len(block.transactions)}`")
				
				if block.transactions:
					st.markdown("**Transaction Details:**")
					for tx in block.transactions:
						st.json({
							"voter_hash": tx.voter_hash[:16] + "...",
							"delegate": tx.delegate,
							"timestamp": time.ctime(tx.timestamp)
						})
				else:
					st.info("Genesis block - no transactions")
	
	with col_right:
		st.markdown("### 🔒 Security Features")
		st.markdown("""
		- **🔐 SHA-256 Hashing:** User identities protected
		- **⛓️ Block Linking:** Immutable transaction history  
		- **🛡️ Smart Contracts:** Automated rule enforcement
		- **🎯 PoS Consensus:** Fair validator selection
		- **✅ One Vote Rule:** Prevents double voting
		""")

with tab2:
	st.subheader("📈 Voting Analytics")
	
	# Vote tally
	tally = {d: 0 for d in DELEGATES}
	for b in blockchain.chain:
		for tx in b.transactions:
			if tx.delegate in tally:
				tally[tx.delegate] += 1
	
	col_chart, col_table = st.columns([2, 1])
	
	with col_chart:
		if sum(tally.values()) > 0:
			st.bar_chart(tally)
		else:
			st.info("📊 No votes cast yet. Chart will appear after first vote.")
	
	with col_table:
		st.markdown("**📋 Vote Summary**")
		for delegate, votes in tally.items():
			percentage = (votes / sum(tally.values()) * 100) if sum(tally.values()) > 0 else 0
			st.metric(delegate, votes, f"{percentage:.1f}%")

with tab3:
	st.subheader("🔍 Voter Lookup")
	lookup_id = st.text_input("🔎 Enter User ID to check voting status", placeholder="e.g. user1")
	
	if lookup_id:
		vh = hash_id(lookup_id)
		age_known = contract.eligible_users.get(vh)
		
		col_info, col_status = st.columns(2)
		
		with col_info:
			st.markdown("**👤 User Information**")
			st.json({
				"user_id": lookup_id,
				"voter_hash": vh[:16] + "...",
				"age": age_known or "Not registered",
				"eligible": "✅ Yes" if age_known and age_known >= 18 else "❌ No"
			})
		
		with col_status:
			st.markdown("**🗳️ Voting Status**")
			if vh in contract.voted:
				# Find the vote
				found_vote = None
				for b in blockchain.chain:
					for tx in b.transactions:
						if tx.voter_hash == vh:
							found_vote = tx
							break
					if found_vote:
						break
				
				if found_vote:
					st.success(f"✅ Voted for {found_vote.delegate}")
					st.caption(f"📅 Cast on: {time.ctime(found_vote.timestamp)}")
				else:
					st.warning("⚠️ Marked as voted but transaction not found")
			else:
				st.info("📋 Has not voted yet")

with tab4:
	st.subheader("🏛️ Validator History")
	
	if len(blockchain.chain) > 1:  # Exclude genesis block
		validators = [b.validator for b in blockchain.chain[1:]]  # Skip genesis
		validator_count = {}
		for v in validators:
			validator_count[v] = validator_count.get(v, 0) + 1
		
		col_history, col_stats = st.columns([2, 1])
		
		with col_history:
			st.markdown("**📈 Validator Selection Timeline**")
			for i, validator in enumerate(reversed(validators[-10:])):  # Last 10
				block_num = len(blockchain.chain) - i
				st.markdown(f"Block {block_num}: `{validator}` {'🆕' if i == 0 else ''}")
		
		with col_stats:
			st.markdown("**📊 Validator Distribution**")
			if validator_count:
				st.bar_chart(validator_count)
				
			st.markdown("**🎯 PoS Selection Criteria**")
			st.markdown("""
			- Age-weighted random selection
			- Only non-voters eligible
			- Fair distribution mechanism
			""")
	else:
		st.info("🔄 No validators yet. Validators are selected when votes are cast.")

st.markdown("---")

# Footer
st.markdown("""
<div style="text-align: center; padding: 2rem; background: rgba(102, 126, 234, 0.05); border-radius: 15px; margin-top: 2rem;">
	<h4 style="color: #667eea; margin-bottom: 1rem;">🛡️ Blockchain Voting System</h4>
	<p style="color: #666; margin-bottom: 0.5rem;">
		<strong>Available Delegates:</strong> {delegates}
	</p>
	<p style="color: #666; font-size: 0.9rem;">
		Powered by Proof-of-Stake consensus • Secured by smart contracts • Built with Streamlit
	</p>
</div>
""".format(delegates=" • ".join(DELEGATES)), unsafe_allow_html=True)
