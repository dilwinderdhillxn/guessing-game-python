import streamlit as st
import random

# -------------------- CONFIG --------------------
st.set_page_config(
    page_title="Number Guessing Game - Dilwinder Singh",
    page_icon="🎯",
    layout="wide"
)

# Difficulty settings
difficulty_config = {
    "Easy": {"range": (1, 50), "hints": 2, "max_attempts": 10},
    "Medium": {"range": (1, 100), "hints": 3, "max_attempts": 12},
    "Hard": {"range": (1, 200), "hints": 5, "max_attempts": 15}
}

# -------------------- FUNCTIONS --------------------
def reset_game():
    """Resets the game based on selected difficulty"""
    difficulty = st.session_state.difficulty
    min_val, max_val = difficulty_config[difficulty]["range"]

    st.session_state.secret_number = random.randint(min_val, max_val)
    st.session_state.attempts = 0
    st.session_state.guess_history = []
    st.session_state.message = ""
    st.session_state.game_over = False
    st.session_state.hints_left = difficulty_config[difficulty]["hints"]
    st.session_state.max_attempts = difficulty_config[difficulty]["max_attempts"]

def initialize_state():
    """Initialize session state"""
    if "difficulty" not in st.session_state:
        st.session_state.difficulty = "Medium"
    if "best_scores" not in st.session_state:
        st.session_state.best_scores = {"Easy": "N/A", "Medium": "N/A", "Hard": "N/A"}
    if "wins" not in st.session_state:
        st.session_state.wins = 0
    if "losses" not in st.session_state:
        st.session_state.losses = 0
    if "secret_number" not in st.session_state:
        reset_game()

def give_hint():
    """Provides a hint by narrowing the range"""
    if st.session_state.hints_left > 0 and not st.session_state.game_over:
        st.session_state.hints_left -= 1
        num = st.session_state.secret_number
        min_val, max_val = difficulty_config[st.session_state.difficulty]["range"]

        # Dynamic range based on guess history
        if st.session_state.guess_history:
            low = min(st.session_state.guess_history + [min_val])
            high = max(st.session_state.guess_history + [max_val])
        else:
            low, high = min_val, max_val

        # Create a narrowed range around secret number
        margin = (max_val - min_val) // 4
        lower_bound = max(min_val, num - margin)
        upper_bound = min(max_val, num + margin)

        return f"💡 Hint: The number is between {lower_bound} and {upper_bound}."
    else:
        return "❌ No hints left!"

# -------------------- CUSTOM CSS --------------------
st.markdown("""
    <style>
        body {
            background-color: white;
            color: black;
        }
        h1 {
            text-align: center;
            color: #d90429;
        }
        .subtitle {
            text-align: center;
            font-size: 20px;
            margin-bottom: 20px;
        }
    </style>
""", unsafe_allow_html=True)

# -------------------- MAIN APP --------------------
initialize_state()

st.image(
    "https://upload.wikimedia.org/wikipedia/en/5/55/Chandigarh_University_seal.png",
    width=120
)

st.markdown("<h1>🎯 Number Guessing Game</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Made by <b>Dilwinder Singh</b> | Chandigarh University</p>", unsafe_allow_html=True)

# Difficulty selection
st.session_state.difficulty = st.selectbox("🎚️ Select Difficulty:", list(difficulty_config.keys()))

col1, col2 = st.columns(2)
with col1:
    if st.button("🔄 Start New Game"):
        reset_game()
        st.success("New game started!")
with col2:
    if st.button("💡 Get Hint"):
        st.info(give_hint())

min_val, max_val = difficulty_config[st.session_state.difficulty]["range"]
st.info(f"Guess a number between {min_val} and {max_val}")

# Input
guess = st.number_input("📝 Enter your guess:", min_value=min_val, max_value=max_val, step=1)

if st.button("✅ Check Guess") and not st.session_state.game_over:
    st.session_state.attempts += 1
    st.session_state.guess_history.append(guess)

    if guess < st.session_state.secret_number:
        st.warning("📉 Try a higher number!")
    elif guess > st.session_state.secret_number:
        st.warning("📈 Try a lower number!")
    else:
        st.success(f"🎉 Correct! You guessed it in {st.session_state.attempts} attempts.")
        st.balloons()
        st.session_state.game_over = True
        st.session_state.wins += 1

        # Update best score
        best = st.session_state.best_scores[st.session_state.difficulty]
        if best == "N/A" or st.session_state.attempts < best:
            st.session_state.best_scores[st.session_state.difficulty] = st.session_state.attempts

    # Check loss condition
    if st.session_state.attempts >= st.session_state.max_attempts and not st.session_state.game_over:
        st.error(f"❌ Game Over! The number was {st.session_state.secret_number}")
        st.session_state.losses += 1
        st.session_state.game_over = True

# Stats
st.write("📊 Previous guesses:", st.session_state.guess_history)
st.write(f"🏆 Best Scores: {st.session_state.best_scores}")
st.write(f"✅ Wins: {st.session_state.wins} | ❌ Losses: {st.session_state.losses}")
st.write(f"💡 Hints Left: {st.session_state.hints_left} | 🎯 Attempts Used: {st.session_state.attempts}/{st.session_state.max_attempts}")

st.markdown("---")
st.markdown("<p style='text-align:center;'>Made with ❤️ by <b>Dilwinder Singh</b></p>", unsafe_allow_html=True)
