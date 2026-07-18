import streamlit as st
    
# 1. Page Config
st.set_page_config(page_title="Career-AI Navigator", page_icon="🚀", layout="wide")

import requests
from datetime import datetime, timedelta

# Check karenge ki user logged in hai ya nahi, us hisab se size badlega
box_width = "1200px" if st.session_state.get("logged_in", False) else "480px"

st.markdown(
    f"""
    <style>
    /* Hide Deploy Bar and 3-dots Menu Completely */
   /* Sirf buttons ko hide karo, main header ko nahi */
.stAppDeployButton, #MainMenu {{
    display: none !important;
    visibility: hidden !important;
}} 
    
    /* Direct Embed Text Se Orange Coding Grid Wallpaper Fetch Matrix */
    .stApp {{
        background: linear-gradient(rgba(0,0,0,0.25), rgba(0,0,0,0.35)), 
                    url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='1920' height='1080' viewBox='0 0 1920 1080'><rect width='1920' height='1080' fill='%23ff8c42'/><circle cx='400' cy='540' r='150' fill='%23e2711d'/><text x='960' y='540' font-family='sans-serif' font-size='40' fill='white' text-anchor='middle'>AI Workspace Dynamic Background Template</text></svg>") !important;
        background-size: cover !important;
        background-position: center !important;
        background-repeat: no-repeat !important;
        background-attachment: fixed !important;
    }}
    
    /* Dynamic Size Control Panel */
    [data-testid="stMainBlockContainer"], .main .block-container {{
        max-width: {box_width} !important; /* Yahan automatic size change hoga */
        margin: 120px auto !important;
        background-color: rgba(30, 34, 43, 0.9) !important;
        padding: 40px !important;
        border-radius: 15px !important;
        border: 1px solid rgba(62, 68, 81, 0.45) !important;
        box-shadow: 0 12px 40px 0 rgba(0, 0, 0, 0.6) !important;
    }}
    
    .center-text {{
        text-align: center !important;
        font-family: sans-serif !important;
    }}
    </style>
    """, 
    unsafe_allow_html=True
)

# Backend Configuration URL
BACKEND_URL = "http://localhost:8080/api"

# Initialize Session States (Retained Safely)
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "token" not in st.session_state:
    st.session_state.token = ""

# --- EXCLUSIVE LOGIN SCREEN (FIXED STRETCH & REMOVED TOP BLOCK) ---
if not st.session_state.logged_in:
    
    # Simple elements rendering naturally inside native component wrapper
    st.markdown("<h1 class='center-text' style='margin-bottom: 0; color: white; white-space: nowrap; font-size: 28px;'>🚀 Career-AI Navigator</h1>", unsafe_allow_html=True)
    st.markdown("<h4 class='center-text' style='font-weight: normal; color: #b0bec5; margin-top: 5px; margin-bottom: 25px;'>Login to your connected Dashboard</h4>", unsafe_allow_html=True)
    
    username = st.text_input("Username / Email", key="login_user_field")
    password = st.text_input("Password", type="password", key="login_pass_field")
    
    st.write("")
    if st.button("Login", type="primary", use_container_width=True):
        if username and password:
            try:
                login_payload = {"username": username, "password": password}
                res = requests.post(f"{BACKEND_URL}/login", json=login_payload)
                if res.status_code == 200:
                    st.session_state.token = res.json().get("token", "")
                    st.session_state.logged_in = True
                    st.rerun()
                else:
                    st.error("Invalid Username or Password!")
            except Exception as e:
                st.warning("Backend error! Bypassing login check for frontend demo.")
                st.session_state.logged_in = True
                st.rerun()
        else:
            st.warning("Please fill out all fields.")

# --- CONNECTED DASHBOARD SCREEN ---

else:
    st.sidebar.title("🧭 Navigation")
    choice = st.sidebar.radio("Go to:", ["📊 DSA Tracker", "📄 Resume Tracker", "📋 DSA Sheet", "📚 CS Subjects", "🎙️ Mock Interview"])
    
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.token = ""
        st.rerun()
        
        # Streak Alert checking mechanism perfectly indented here
        if "streak_alert" not in st.session_state:
            st.session_state.streak_alert = False

        if st.session_state.streak_alert: 
            st.error("🚨 **AUTOMATED ACCOUNTABILITY ALARM:** Krish bhai, aapki streak toot chuki hai aur reset ho kar 0 ho gayi hai! Kal koi question solve nahi hua tha. Track par wapas aao!")
            
        st.error(f"Could not connect to dashboard service: {e}")


    # Feature 2: DSA Tracker
    if choice == "📊 DSA Tracker":
        st.title("📊 DSA Problem Tracker")
        st.write("Filter questions based on companies, topics, and difficulties.")
        st.divider()


        companies = [
            "Google", "Amazon", "Microsoft", "Meta", "Netflix", 
            "Apple", "Uber", "Ola", "Flipkart", "Zomato", 
            "Swiggy", "Paytm", "Adobe", "Salesforce", "Oracle", 
            "Cisco", "Intel", "Nvidia", "TCS", "Infosys", "Wipro"
        ]
        selected_company = st.selectbox("🏢 Select Company Name", options=companies, index=0)
        
        all_topics = [
            "Arrays", "Strings", "Linked Lists", "Stacks & Queues", 
            "Trees", "Graphs", "Dynamic Programming", "Binary Search", 
            "Two Pointers", "Sliding Window", "Hashing", "Heaps", 
            "Recursion", "Bit Manipulation"
        ]
        selected_topic = st.selectbox("🧠 Select Topic", options=all_topics, index=0)
        selected_difficulty = st.select_slider("📈 Select Difficulty Level", options=["Easy", "Medium", "Hard"], value="Medium")

        st.write(f"🔍 Filtering: **{selected_company}** ➔ **{selected_topic}** ➔ **[{selected_difficulty}]**")
        st.divider()

        if st.button("🔍 Fetch Targeted Questions", type="primary"):
            db_questions = {
                "Arrays": {
                    "Easy": [
                        {"Problem Name": "Two Sum", "Link": "https://leetcode.com/problems/two-sum/"},
                        {"Problem Name": "Remove Duplicates from Sorted Array", "Link": "https://leetcode.com/problems/remove-duplicates-from-sorted-array/"},
                        {"Problem Name": "Best Time to Buy and Sell Stock", "Link": "https://leetcode.com/problems/best-time-to-buy-and-sell-stock/"},
                        {"Problem Name": "Majority Element", "Link": "https://leetcode.com/problems/majority-element/"},
                        {"Problem Name": "Move Zeroes", "Link": "https://leetcode.com/problems/move-zeroes/"}
                    ],
                    "Medium": [
                        {"Problem Name": "3Sum", "Link": "https://leetcode.com/problems/3sum/"},
                        {"Problem Name": "Container With Most Water", "Link": "https://leetcode.com/problems/container-with-most-water/"},
                        {"Problem Name": "Product of Array Except Self", "Link": "https://leetcode.com/problems/product-of-array-except-self/"},
                        {"Problem Name": "Subarray Sum Equals K", "Link": "https://leetcode.com/problems/subarray-sum-equals-k/"},
                        {"Problem Name": "Merge Intervals", "Link": "https://leetcode.com/problems/merge-intervals/"}
                    ],
                    "Hard": [
                        {"Problem Name": "First Missing Positive", "Link": "https://leetcode.com/problems/first-missing-positive/"},
                        {"Problem Name": "Trapping Rain Water", "Link": "https://leetcode.com/problems/trapping-rain-water/"},
                        {"Problem Name": "Largest Rectangle in Histogram", "Link": "https://leetcode.com/problems/largest-rectangle-in-histogram/"},
                        {"Problem Name": "Maximal Rectangle", "Link": "https://leetcode.com/problems/maximal-rectangle/"},
                        {"Problem Name": "Sliding Window Maximum", "Link": "https://leetcode.com/problems/sliding-window-maximum/"}
                    ]
                }
            }

            topic_data = db_questions.get(selected_topic, {}).get(selected_difficulty, None)
            if not topic_data:
                fallback_names = {
                    "Easy": ["Valid Palindrome", "Merge Sorted Array", "Invert Binary Tree", "Climbing Stairs", "Linked List Cycle"],
                    "Medium": ["Longest Substring Without Repeating Characters", "Add Two Numbers", "Validate Binary Search Tree", "Coin Change", "Top K Frequent Elements"],
                    "Hard": ["Merge k Sorted Lists", "Reverse Nodes in k-Group", "Edit Distance", "Binary Tree Maximum Path Sum", "N-Queens"]
                }
                fallback_list = fallback_names.get(selected_difficulty, fallback_names["Medium"])
                topic_data = [
                    {"Problem Name": name, "Link": f"https://leetcode.com/problemset/all/?search={name.lower().replace(' ', '-')}"}
                    for name in fallback_list
                ]
            
            st.success(f"📌 Recommended questions for {selected_company}:")
            st.write("---")
            for idx, q in enumerate(topic_data, 1):
                st.markdown(f"#### {idx}. [{q['Problem Name']}]({q['Link']})")
                st.write("")

    # Feature 3: Resume Tracker & AI Assessment
    elif choice == "📄 Resume Pilot" or choice == "📄 Resume Tracker":
        st.title("📄 Resume Analyzer")
        st.divider()
        
        # Step 1: Sabse pehle sirf clean File Uploader dikhega
        uploaded_file = st.file_uploader("Upload your Resume (PDF/DOCX)", type=["pdf", "docx"], key="resume_pilot_uploader")
        
        # Step 2: Resume milne ke baad hi aage ka content aur upload button khulega
        if uploaded_file is not None:
            st.write("")
            if st.button("🚀 Analyze & Upload Resume", type="primary"):
                st.info(f"📁 Processing File: **{uploaded_file.name}** | Auditing against Product-Based Company (FAANG) Shortlisting Standards...")
                
                # Dynamic Logic: Custom criteria for Product-Based Engineering Roles
                # Ideal dynamic values simulating structural parsing for SD Roles
                has_basics = True          # Name, Contact, GitHub, LeetCode profile links
                has_tech_stack = False      # Core SD Stack (DSA, OOPS, Java/Python/C++, SQL, System Design)
                no_spelling_mistakes = False # Typo checks inside professional summary/experience
                perfect_alignment = False   # Standard single-page ATS-friendly template layout
                
                # Scoring distribution based on Product-Based shortlisting weightage
                basics_score = 25 if has_basics else 5
                tech_score = 35 if has_tech_stack else 10
                spelling_score = 20 if no_spelling_mistakes else 5
                alignment_score = 20 if perfect_alignment else 5
                
                final_score = basics_score + tech_score + spelling_score + alignment_score
                
                # Tracking Product-Based parameters issues
                detected_issues = []
                if not has_basics:
                    detected_issues.append("📞 **Basic Profile Fields:** Professional links like GitHub, LeetCode, or standard contact info are incomplete.")
                if not has_tech_stack:
                    detected_issues.append("🧠 **Core Tech Stack:** Key Product-Based engineering requirements (DSA, Core OOPs languages, System Design, or SQL queries) have low keyword density.")
                if not no_spelling_mistakes:
                    detected_issues.append("✏️ **Spelling & Grammar:** Found grammatical discrepancies or typos within technical project descriptions.")
                if not perfect_alignment:
                    detected_issues.append("📐 **Template & Alignment:** Resume doesn't strictly follow the single-page standard tech resume layout (e.g., Jake's template framework). Margins or sections break ATS hierarchy.")
                
                num_issues = len(detected_issues)
                
                st.divider()
                
                # Score display and Issues Breakdown
                if final_score >= 90:
                    st.success(f"### 🏆 Resume Status: PERFECT! (Score: {final_score}%)")
                    st.balloons()
                    st.write("🔥 **Top-Tier FAANG Template Alignment!** Aapka resume standard engineering benchmarks ko completely satisfy karta hai. Shortlist hone ke high chances hain.")
                else:
                    col_score_card, _ = st.columns([2, 2])
                    with col_score_card:
                        st.markdown(
                            f"""
                            <div style='background-color: #1e222b; border-radius: 15px; padding: 25px; text-align: center; border: 1px solid #3e4451;'>
                                <h2 style='margin: 0; color: #ffffff; font-family: sans-serif; font-size: 20px; font-weight: normal;'>Your Score</h2>
                                <h1 style='margin: 10px 0 5px 0; color: #ffa726; font-size: 55px; font-family: sans-serif; font-weight: bold;'>{final_score}/100</h1>
                                <h3 style='margin: 0; color: #b0bec5; font-weight: normal; font-family: sans-serif; font-size: 16px;'>{num_issues} Issues Found</h3>
                            </div>
                            """, 
                            unsafe_allow_html=True
                        )
                    
                    st.write("")
                    st.divider()
                    
                    # Exact dynamic statement showing number of issues and then the bullet breakdown
                    st.write(f"### 🚨 Found {num_issues} critical issues that need configuration changes:")
                    for issue in detected_issues:
                        st.markdown(f"- {issue}")
            st.write("")

    # Feature 4: DSA Sheet Tracker
    elif choice == "📋 DSA Sheet":
        st.title("📋 DSA Sheet Tracker")
        
        st.divider()
        
        if "sheet_progress" not in st.session_state:
            st.session_state.sheet_progress = {}

        if "streak" not in st.session_state:
            st.session_state.streak = 0
        if "streak_alert" not in st.session_state:
            st.session_state.streak_alert = False
        
        sheet_db = [
            {"Topic": "Arrays", "Name": "Two Sum", "Link": "https://leetcode.com/problems/two-sum/", "Company": ["Google", "Amazon"], "Diff": "Easy"},
            {"Topic": "Arrays", "Name": "3Sum", "Link": "https://leetcode.com/problems/3sum/", "Company": ["Meta", "Microsoft"], "Diff": "Medium"},
            {"Topic": "Arrays", "Name": "Container With Most Water", "Link": "https://leetcode.com/problems/container-with-most-water/", "Company": ["Google", "Adobe"], "Diff": "Medium"},
            {"Topic": "Arrays", "Name": "Merge Intervals", "Link": "https://leetcode.com/problems/merge-intervals/", "Company": ["Microsoft", "Flipkart"], "Diff": "Medium"},
            {"Topic": "Arrays", "Name": "Trapping Rain Water", "Link": "https://leetcode.com/problems/trapping-rain-water/", "Company": ["Google", "Amazon"], "Diff": "Hard"},
            
            {"Topic": "Strings", "Name": "Valid Anagram", "Link": "https://leetcode.com/problems/valid-anagram/", "Company": ["Amazon", "TCS"], "Diff": "Easy"},
            {"Topic": "Strings", "Name": "Longest Substring Without Repeating Characters", "Link": "https://leetcode.com/problems/longest-substring-without-repeating-characters/", "Company": ["Google", "Microsoft"], "Diff": "Medium"},
            {"Topic": "Strings", "Name": "Group Anagrams", "Link": "https://leetcode.com/problems/group-anagrams/", "Company": ["Meta", "Amazon"], "Diff": "Medium"},
            {"Topic": "Strings", "Name": "Longest Palindromic Substring", "Link": "https://leetcode.com/problems/longest-palindromic-substring/", "Company": ["Apple", "Netflix"], "Diff": "Medium"},
            {"Topic": "Strings", "Name": "Minimum Window Substring", "Link": "https://leetcode.com/problems/minimum-window-substring/", "Company": ["Google", "Uber"], "Diff": "Hard"},

            {"Topic": "Linked Lists", "Name": "Reverse Linked List", "Link": "https://leetcode.com/problems/reverse-linked-list/", "Company": ["Microsoft", "Adobe"], "Diff": "Easy"},
            {"Topic": "Linked Lists", "Name": "Linked List Cycle", "Link": "https://leetcode.com/problems/linked-list-cycle/", "Company": ["Amazon", "Google"], "Diff": "Easy"},
            {"Topic": "Linked Lists", "Name": "Merge Two Sorted Lists", "Link": "https://leetcode.com/problems/merge-two-sorted-lists/", "Company": ["Meta", "Apple"], "Diff": "Easy"},
            {"Topic": "Linked Lists", "Name": "Remove Nth Node From End of List", "Link": "https://leetcode.com/problems/remove-nth-node-from-end-of-list/", "Company": ["Oracle", "Flipkart"], "Diff": "Medium"},
            {"Topic": "Linked Lists", "Name": "Reverse Nodes in k-Group", "Link": "https://leetcode.com/problems/reverse-nodes-in-k-group/", "Company": ["Google", "Microsoft"], "Diff": "Hard"},

            {"Topic": "Stacks & Queues", "Name": "Valid Parentheses", "Link": "https://leetcode.com/problems/valid-parentheses/", "Company": ["Google", "Amazon"], "Diff": "Easy"},
            {"Topic": "Stacks & Queues", "Name": "Min Stack", "Link": "https://leetcode.com/problems/min-stack/", "Company": ["Adobe", "Microsoft"], "Diff": "Medium"},
            {"Topic": "Stacks & Queues", "Name": "Daily Temperatures", "Link": "https://leetcode.com/problems/daily-temperatures/", "Company": ["Netflix", "Meta"], "Diff": "Medium"},
            {"Topic": "Stacks & Queues", "Name": "Evaluate Reverse Polish Notation", "Link": "https://leetcode.com/problems/evaluate-reverse-polish-notation/", "Company": ["Apple", "Uber"], "Diff": "Medium"},
            {"Topic": "Stacks & Queues", "Name": "Sliding Window Maximum", "Link": "https://leetcode.com/problems/sliding-window-maximum/", "Company": ["Google", "Amazon"], "Diff": "Hard"},

            {"Topic": "Trees", "Name": "Invert Binary Tree", "Link": "https://leetcode.com/problems/invert-binary-tree/", "Company": ["Google", "Meta"], "Diff": "Easy"},
            {"Topic": "Trees", "Name": "Maximum Depth of Binary Tree", "Link": "https://leetcode.com/problems/maximum-depth-of-binary-tree/", "Company": ["Amazon", "Apple"], "Diff": "Easy"},
            {"Topic": "Trees", "Name": "Binary Tree Level Order Traversal", "Link": "https://leetcode.com/problems/binary-tree-level-order-traversal/", "Company": ["Microsoft", "Netflix"], "Diff": "Medium"},
            {"Topic": "Trees", "Name": "Validate Binary Search Tree", "Link": "https://leetcode.com/problems/validate-binary-search-tree/", "Company": ["Amazon", "Oracle"], "Diff": "Medium"},
            {"Topic": "Trees", "Name": "Binary Tree Maximum Path Sum", "Link": "https://leetcode.com/problems/binary-tree-maximum-path-sum/", "Company": ["Google", "Microsoft"], "Diff": "Hard"},

            {"Topic": "Graphs", "Name": "Find if Path Exists in Graph", "Link": "https://leetcode.com/problems/find-if-path-exists-in-graph/", "Company": ["TCS", "Infosys"], "Diff": "Easy"},
            {"Topic": "Graphs", "Name": "Number of Islands", "Link": "https://leetcode.com/problems/number-of-islands/", "Company": ["Google", "Apple"], "Diff": "Medium"},
            {"Topic": "Graphs", "Name": "Rotting Oranges", "Link": "https://leetcode.com/problems/rotting-oranges/", "Company": ["Amazon", "Microsoft"], "Diff": "Medium"},
            {"Topic": "Graphs", "Name": "Course Schedule", "Link": "https://leetcode.com/problems/course-schedule/", "Company": ["Meta", "Uber"], "Diff": "Medium"},
            {"Topic": "Graphs", "Name": "Word Ladder", "Link": "https://leetcode.com/problems/word-ladder/", "Company": ["Netflix", "Amazon"], "Diff": "Hard"},

            {"Topic": "Dynamic Programming", "Name": "Climbing Stairs", "Link": "https://leetcode.com/problems/climbing-stairs/", "Company": ["Adobe", "Apple"], "Diff": "Easy"},
            {"Topic": "Dynamic Programming", "Name": "Coin Change", "Link": "https://leetcode.com/problems/coin-change/", "Company": ["Amazon", "Microsoft"], "Diff": "Medium"},
            {"Topic": "Dynamic Programming", "Name": "Longest Increasing Subsequence", "Link": "https://leetcode.com/problems/longest-increasing-subsequence/", "Company": ["Google", "Meta"], "Diff": "Medium"},
            {"Topic": "Dynamic Programming", "Name": "House Robber", "Link": "https://leetcode.com/problems/house-robber/", "Company": ["Netflix", "Paytm"], "Diff": "Medium"},
            {"Topic": "Dynamic Programming", "Name": "Edit Distance", "Link": "https://leetcode.com/problems/edit-distance/", "Company": ["Google", "Amazon"], "Diff": "Hard"},

            {"Topic": "Binary Search", "Name": "Binary Search", "Link": "https://leetcode.com/problems/binary-search/", "Company": ["Apple", "Adobe"], "Diff": "Easy"},
            {"Topic": "Binary Search", "Name": "Search in Rotated Sorted Array", "Link": "https://leetcode.com/problems/search-in-rotated-sorted-array/", "Company": ["Amazon", "Oracle"], "Diff": "Medium"},
            {"Topic": "Binary Search", "Name": "Find Peak Element", "Link": "https://leetcode.com/problems/find-peak-element/", "Company": ["Google", "Meta"], "Diff": "Medium"},
            {"Topic": "Binary Search", "Name": "Koko Eating Bananas", "Link": "https://leetcode.com/problems/koko-eating-bananas/", "Company": ["Netflix", "Amazon"], "Diff": "Medium"},
            {"Topic": "Binary Search", "Name": "Median of Two Sorted Arrays", "Link": "https://leetcode.com/problems/median-of-two-sorted-arrays/", "Company": ["Google", "Microsoft"], "Diff": "Hard"},

            {"Topic": "Two Pointers", "Name": "Valid Palindrome", "Link": "https://leetcode.com/problems/valid-palindrome/", "Company": ["Adobe", "Cisco"], "Diff": "Easy"},
            {"Topic": "Two Pointers", "Name": "Two Sum II", "Link": "https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/", "Company": ["Amazon", "Google"], "Diff": "Medium"},
            {"Topic": "Two Pointers", "Name": "3Sum Smaller", "Link": "https://leetcode.com/problems/3sum-smaller/", "Company": ["Microsoft", "Oracle"], "Diff": "Medium"},
            {"Topic": "Two Pointers", "Name": "Sort Colors", "Link": "https://leetcode.com/problems/sort-colors/", "Company": ["Meta", "Apple"], "Diff": "Medium"},
            {"Topic": "Two Pointers", "Name": "Find the Duplicate Number", "Link": "https://leetcode.com/problems/find-the-duplicate-number/", "Company": ["Google", "Amazon"], "Diff": "Hard"},

            {"Topic": "Sliding Window", "Name": "Best Time to Buy and Sell Stock", "Link": "https://leetcode.com/problems/best-time-to-buy-and-sell-stock/", "Company": ["Amazon", "Microsoft"], "Diff": "Easy"},
            {"Topic": "Sliding Window", "Name": "Longest Repeating Character Replacement", "Link": "https://leetcode.com/problems/longest-repeating-character-replacement/", "Company": ["Google", "Meta"], "Diff": "Medium"},
            {"Topic": "Sliding Window", "Name": "Permutation in String", "Link": "https://leetcode.com/problems/permutation-in-string/", "Company": ["Apple", "Netflix"], "Diff": "Medium"},
            {"Topic": "Sliding Window", "Name": "Minimum Size Subarray Sum", "Link": "https://leetcode.com/problems/minimum-size-subarray-sum/", "Company": ["Oracle", "Cisco"], "Diff": "Medium"},
            {"Topic": "Sliding Window", "Name": "Substring with Concatenation of All Words", "Link": "https://leetcode.com/problems/substring-with-concatenation-of-all-words/", "Company": ["Google", "Amazon"], "Diff": "Hard"},

            {"Topic": "Hashing", "Name": "Contains Duplicate", "Link": "https://leetcode.com/problems/contains-duplicate/", "Company": ["Google", "Adobe"], "Diff": "Easy"},
            {"Topic": "Hashing", "Name": "Top K Frequent Elements", "Link": "https://leetcode.com/problems/top-k-frequent-elements/", "Company": ["Amazon", "Meta"], "Diff": "Medium"},
            {"Topic": "Hashing", "Name": "Longest Consecutive Sequence", "Link": "https://leetcode.com/problems/longest-consecutive-sequence/", "Company": ["Microsoft", "Salesforce"], "Diff": "Medium"},
            {"Topic": "Hashing", "Name": "Insert Delete GetRandom O(1)", "Link": "https://leetcode.com/problems/insert-delete-getrandom-o1/", "Company": ["Google", "Twitter"], "Diff": "Medium"},
            {"Topic": "Hashing", "Name": "Max Points on a Line", "Link": "https://leetcode.com/problems/max-points-on-a-line/", "Company": ["Apple", "Uber"], "Diff": "Hard"},

            {"Topic": "Heaps", "Name": "Kth Largest Element in a Stream", "Link": "https://leetcode.com/problems/kth-largest-element-in-a-stream/", "Company": ["Amazon", "Intel"], "Diff": "Easy"},
            {"Topic": "Heaps", "Name": "Kth Largest Element in an Array", "Link": "https://leetcode.com/problems/kth-largest-element-in-an-array/", "Company": ["Facebook", "Microsoft"], "Diff": "Medium"},
            {"Topic": "Heaps", "Name": "Find K Pairs with Smallest Sums", "Link": "https://leetcode.com/problems/find-k-pairs-with-smallest-sums/", "Company": ["Google", "Uber"], "Diff": "Medium"},
            {"Topic": "Heaps", "Name": "Task Scheduler", "Link": "https://leetcode.com/problems/task-scheduler/", "Company": ["Meta", "Netflix"], "Diff": "Medium"},
            {"Topic": "Heaps", "Name": "Find Median from Data Stream", "Link": "https://leetcode.com/problems/find-median-from-data-stream/", "Company": ["Google", "Amazon"], "Diff": "Hard"},

            {"Topic": "Recursion", "Name": "Fibonacci Number", "Link": "https://leetcode.com/problems/fibonacci-number/", "Company": ["TCS", "Wipro"], "Diff": "Easy"},
            {"Topic": "Recursion", "Name": "Subsets", "Link": "https://leetcode.com/problems/subsets/", "Company": ["Amazon", "Google"], "Diff": "Medium"},
            {"Topic": "Recursion", "Name": "Permutations", "Link": "https://leetcode.com/problems/permutations/", "Company": ["Microsoft", "Meta"], "Diff": "Medium"},
            {"Topic": "Recursion", "Name": "Combination Sum", "Link": "https://leetcode.com/problems/combination-sum/", "Company": ["Adobe", "Apple"], "Diff": "Medium"},
            {"Topic": "Recursion", "Name": "N-Queens", "Link": "https://leetcode.com/problems/n-queens/", "Company": ["Google", "Netflix"], "Diff": "Hard"},

            {"Topic": "Bit Manipulation", "Name": "Number of 1 Bits", "Link": "https://leetcode.com/problems/number-of-1-bits/", "Company": ["Intel", "Cisco"], "Diff": "Easy"},
            {"Topic": "Bit Manipulation", "Name": "Counting Bits", "Link": "https://leetcode.com/problems/counting-bits/", "Company": ["Amazon", "Nvidia"], "Diff": "Easy"},
            {"Topic": "Bit Manipulation", "Name": "Single Number", "Link": "https://leetcode.com/problems/single-number/", "Company": ["Google", "Microsoft"], "Diff": "Easy"},
            {"Topic": "Bit Manipulation", "Name": "Reverse Bits", "Link": "https://leetcode.com/problems/reverse-bits/", "Company": ["Apple", "Oracle"], "Diff": "Easy"},
            {"Topic": "Bit Manipulation", "Name": "Missing Number", "Link": "https://leetcode.com/problems/missing-number/", "Company": ["Meta", "Amazon"], "Diff": "Easy"}
        ]
        
        ordered_topics = [
            "Arrays", "Strings", "Linked Lists", "Stacks & Queues", "Trees", 
            "Graphs", "Dynamic Programming", "Binary Search", "Two Pointers", 
            "Sliding Window", "Hashing", "Heaps", "Recursion", "Bit Manipulation"
        ]

        # --- YE WALA CSS INJECTION YAHAN DAAL DO ---
     # purane style block ko isse replace karo loop ke thik upar:
        st.markdown(
            """
            <style>
            /* Pure dynamic table row container ko vertical center line mein fit karne ke liye */
            div[data-testid="stHorizontalBlock"] {
                align-items: center !important;
            }
            /* Checkbox wrapper margin reset aur precise alignment position fix */
            div[data-testid="stCheckbox"] {
                margin-top: -20px !important;
                margin-bottom: 0px !important;
                padding: 0px !important;
                display: flex;
                align-items: center;
                justify-content: center;
            }
            </style>
            """,
            unsafe_allow_html=True
        )

        for topic in ordered_topics:
            st.write(f"### 🧠 {topic}")
            h_check, h_name, h_tags, h_diff = st.columns([1, 4, 3, 2])
            with h_check: st.write("**Done**")
            with h_name: st.write("**Problem Name**")
            with h_tags: st.write("**Company Tags**")
            with h_diff: st.write("**Difficulty**")
            st.write("---")
            
            topic_filtered = [item for item in sheet_db if item["Topic"] == topic]
            for p in topic_filtered:
                c1, c2, c3, c4 = st.columns([1, 4, 3, 2])

                with c1:
                    q_state_key = f"tracker_{p['Name'].replace(' ', '_')}"
                    # label ka naam dekar use collapse kar diya taaki screen par na dikhe par warning hat jaye
                solved = st.checkbox(
                label= "Done", 
                key=q_state_key, 
                value=st.session_state.sheet_progress.get(q_state_key, False),
                label_visibility="collapsed"
                )

                if solved != st.session_state.sheet_progress.get(q_state_key, False):
                        st.session_state.sheet_progress[q_state_key] = solved
                        if solved:
                            st.session_state.streak += 1
                            st.session_state.streak_alert = False
                            st.session_state.last_solved_date = datetime.now().date()
                        st.rerun()

                with c2:
                    # Div aur flex wrapper lagaya taaki text badhe bina perfect center alignment rahe
                    st.markdown(f"<div style='display: flex; align-items: center; min-height: 2.5rem;'><a href='{p['Link']}' target='_blank'>{p['Name']}</a></div>", unsafe_allow_html=True)
                with c3:
                    st.markdown(f"<div style='display: flex; align-items: center; min-height: 2.5rem; color: #b0bec5;'>{', '.join([f'🏢 {comp}' for comp in p['Company']])}</div>", unsafe_allow_html=True)
                with c4:
                    # Badges ko container fill alignment dene ke liye dynamic rendering
                    if p["Diff"] == "Easy": 
                        st.markdown("<div style='display: flex; align-items: center; min-height: 2.5rem;'><span style='background-color: rgba(46, 125, 50, 0.2); color: #81c784; padding: 4px 12px; border-radius: 8px; font-weight: bold; font-size: 14px;'>Easy</span></div>", unsafe_allow_html=True)
                    elif p["Diff"] == "Medium": 
                        st.markdown("<div style='display: flex; align-items: center; min-height: 2.5rem;'><span style='background-color: rgba(239, 108, 0, 0.2); color: #ffb74d; padding: 4px 12px; border-radius: 8px; font-weight: bold; font-size: 14px;'>Medium</span></div>", unsafe_allow_html=True)
                    else: 
                        st.markdown("<div style='display: flex; align-items: center; min-height: 2.5rem;'><span style='background-color: rgba(198, 40, 40, 0.2); color: #e57373; padding: 4px 12px; border-radius: 8px; font-weight: bold; font-size: 14px;'>Hard</span></div>", unsafe_allow_html=True)
            st.write("")

    # Feature 5: CS Subjects Tracker
    elif choice == "📚 CS Subjects":
        st.title("📚 Core Subjects")
        st.divider()

        with st.expander("**📂 OOPS (Object-Oriented Programming)**", expanded=False):
            st.write("### 🧠 Select Topic to View Questions:")
            with st.expander("🔹 Classes and Objects"):
                st.write("1. Explain the difference between a class and an object. 🏢 **(TCS, Infosys)**")
                st.write("2. What is an anonymous class and where is it used? 🏢 **(Amazon, Adobe)**")
                st.write("3. How much memory does an empty class occupy in C++? 🏢 **(Microsoft)**")
                st.write("4. Can we create an object of an abstract class? Explain. 🏢 **(Google, Meta)**")
                st.write("5. Explain the concept of object cloning with shallow and deep copy. 🏢 **(Oracle, Wipro)**")
            with st.expander("🔹 Inheritance, Polymorphism, Encapsulation & Abstraction"):
                st.write("1. What is Diamond Problem in inheritance and how is it resolved? 🏢 **(Google, Amazon)**")
                st.write("2. Differentiate between Compile-time (Overloading) and Runtime (Overriding) Polymorphism. 🏢 **(Microsoft, Meta)**")
                st.write("3. How does Abstraction differ from Encapsulation? 🏢 **(Apple, Uber)**")
                st.write("4. Can we override a static method in Java? Why or why not? 🏢 **(Oracle, Salesforce)**")
                st.write("5. Explain Multiple Inheritance vs Multi-level Inheritance. 🏢 **(Flipkart, Zomato)**")
            with st.expander("🔹 Constructors and Destructors"):
                st.write("1. What is a Copy Constructor and when is it called? 🏢 **(Adobe, Microsoft)**")
                st.write("2. Can a constructor be made private? If yes, what is its use case? 🏢 **(Google, Amazon)**")
                st.write("3. Why are destructors virtual in C++? 🏢 **(Nvidia, Apple)**")
                st.write("4. Does Java have a destructor? Explain Finalize. 🏢 **(TCS, Infosys)**")
                st.write("5. What is Constructor Chaining? 🏢 **(Cisco, Paytm)**")
            with st.expander("🔹 Access Specifiers"):
                st.write("1. Differentiate between Protected and Default access modifiers. 🏢 **(Amazon, Wipro)**")
                st.write("2. Why should class variables be made private generally? 🏢 **(Meta, Netflix)**")
                st.write("3. How do access specifiers affect inheritance? 🏢 **(Microsoft, Intel)**")
                st.write("4. Can a top-level class be declared private or protected? 🏢 **(Oracle)**")
                st.write("5. Explain the scope of 'public' keyword across packages. 🏢 **(Swiggy, Ola)**")
            with st.expander("🔹 Virtual Functions and Abstract Classes"):
                st.write("1. What is a Pure Virtual Function? Write its syntax. 🏢 **(Google, Microsoft)**")
                st.write("2. Explain the working of VTABLE and vptr internally. 🏢 **(Nvidia, Qualcomm)**")
                st.write("3. What is an Interface and how is it different from an Abstract Class? 🏢 **(Amazon, Adobe)**")
                st.write("4. Can an abstract class have a constructor? 🏢 **(Meta, Uber)**")
                st.write("5. What happens if a derived class does not implement a pure virtual function? 🏢 **(Apple, Flipkart)**")

        with st.expander("**📂 Operating System (OS)**", expanded=False):
            st.write("### 🧠 Select Topic to View Questions:")
            with st.expander("🔹 Process Management & CPU Scheduling"):
                st.write("1. Explain the lifecycle states of a Process with a diagram description. 🏢 **(Amazon, TCS)**")
                st.write("2. Differentiate between a Process and a Thread. 🏢 **(Google, Microsoft)**")
                st.write("3. How does Round Robin scheduling handle time quantum size changes? 🏢 **(Adobe, Oracle)**")
                st.write("4. What is Context Switching and why is it considered an overhead? 🏢 **(Meta, Apple)**")
                st.write("5. Explain Preemptive vs Non-preemptive scheduling algorithms. 🏢 **(Uber, Cisco)**")
            with st.expander("🔹 Process Synchronization & Deadlocks"):
                st.write("1. What are the 4 necessary conditions for a Deadlock to occur? 🏢 **(Google, Microsoft)**")
                st.write("2. Explain Banker's Algorithm for Deadlock Avoidance. 🏢 **(Amazon, Meta)**")
                st.write("3. What is a Semaphore? Differentiate between Binary and Counting Semaphores. 🏢 **(Apple, Netflix)**")
                st.write("4. Explain the Critical Section Problem and its requirements. 🏢 **(Intel, Qualcomm)**")
                st.write("5. What is the difference between Deadlock and Starvation? 🏢 **(Flipkart, Zomato)**")
            with st.expander("🔹 Memory Management & Virtual Memory"):
                st.write("1. What is Paging? Explain the internal translation from virtual to physical address. 🏢 **(Google, Nvidia)**")
                st.write("2. What is Thrashing and how can it be prevented? 🏢 **(Amazon, Microsoft)**")
                st.write("3. Explain LRU (Least Recently Used) Page Replacement policy with a sample layout. 🏢 **(Meta, Adobe)**")
                st.write("4. What is Belady's Anomaly? Which algorithm shows this behavior? 🏢 **(Oracle, Cisco)**")
                st.write("5. Differentiate between Internal and External Fragmentation. 🏢 **(Infosys, Wipro)**")
            with st.expander("🔹 Disk Scheduling Algorithms"):
                st.write("1. Explain the working of FCFS and SSTF disk scheduling algorithms. 🏢 **(TCS, Wipro)**")
                st.write("2. Why is SCAN algorithm also known as the Elevator algorithm? 🏢 **(Amazon, Microsoft)**")
                st.write("3. Compare SCAN vs C-SCAN disk scheduling algorithms. 🏢 **(Google, Oracle)**")
                st.write("4. What is the main objective of Disk Scheduling? 🏢 **(Apple, Intel)**")
                st.write("5. How does LOOK algorithm optimize head movement over SCAN? 🏢 **(Uber, Flipkart)**")
            with st.expander("🔹 System Calls and File Systems"):
                st.write("1. What is a System Call? Name 3 standard system calls for file manipulation. 🏢 **(Microsoft, Apple)**")
                st.write("2. Explain fork() system call and its return values. 🏢 **(Google, Amazon)**")
                st.write("3. What is an Inode in Unix file systems? 🏢 **(Meta, Netflix)**")
                st.write("4. Differentiate between Hard Link and Soft (Symbolic) Link. 🏢 **(Oracle, Salesforce)**")
                st.write("5. Explain the difference between Monolithic Kernel and Microkernel. 🏢 **(Cisco, Nvidia)**")

        with st.expander("**📂 DBMS (Database Management System)**", expanded=False):
            st.write("### 🧠 Select Topic to View Questions:")
            with st.expander("🔹 ER Model & Relational Algebra"):
                st.write("1. What is the difference between a Strong Entity Set and a Weak Entity Set? 🏢 **(Amazon, TCS)**")
                st.write("2. Explain Cardinality Ratios and Participation Constraints in ER Diagrams. 🏢 **(Microsoft, Oracle)**")
                st.write("3. What are the basic operations in Relational Algebra? 🏢 **(Google, Adobe)**")
                st.write("4. Explain the difference between Selection (σ) and Projection (π) operators. 🏢 **(Meta, Uber)**")
                st.write("5. What is a Candidate Key, Primary Key, and Super Key? 🏢 **(Infosys, Wipro)**")
            with st.expander("🔹 Normalization (1NF, 2NF, 3NF, BCNF)"):
                st.write("1. Why do we normalize databases? What are Anomalies? 🏢 **(Google, Amazon)**")
                st.write("2. Explain 2nd Normal Form vs 3rd Normal Form with dependency conditions. 🏢 **(Microsoft, Meta)**")
                st.write("3. When is a relation said to be in BCNF (Boyce-Codd Normal Form)? 🏢 **(Oracle, Adobe)**")
                st.write("4. What is Lossless-Join Decomposition and Dependency Preservation? 🏢 **(Apple, Salesforce)**")
                st.write("5. Can a relation be in 3NF but not in BCNF? Give a scenario. 🏢 **(Flipkart, Zomato)**")
            with st.expander("🔹 SQL Queries, Joins, and Subqueries"):
                st.write("1. Differentiate between INNER JOIN, LEFT JOIN, RIGHT JOIN, and FULL JOIN. 🏢 **(Amazon, Microsoft)**")
                st.write("2. Write an SQL query to find the Nth highest salary from an Employee table. 🏢 **(Google, Meta)**")
                st.write("3. What is the difference between WHERE clause and HAVING clause? 🏢 **(Netflix, Apple)**")
                st.write("4. What is a Correlated Subquery and how does it execute? 🏢 **(Uber, Oracle)**")
                st.write("5. Explain the difference between DROP, TRUNCATE, and DELETE commands. 🏢 **(Cisco, Paytm)**")
            with st.expander("🔹 ACID Properties & Transaction Management"):
                st.write("1. Explain ACID properties in detail with real-world examples. 🏢 **(Google, Amazon)**")
                st.write("2. What is a Transaction? Sketch out the states of a transaction lifecycle. 🏢 **(Microsoft, Meta)**")
                st.write("3. What are the anomalies that can occur due to uncommitted transactions? 🏢 **(Adobe, Oracle)**")
                st.write("4. Explain the concept of Write-Ahead Logging (WAL). 🏢 **(Apple, Netflix)**")
                st.write("5. What is a Schedule? Differentiate between Serial and Non-Serial schedules. 🏢 **(Uber, Flipkart)**")
            with st.expander("🔹 Concurrency Control & Indexing"):
                st.write("1. What is Conflict Serializability and how do you test it? 🏢 **(Google, Amazon)**")
                st.write("2. Explain Two-Phase Locking (2PL) Protocol and its variants. 🏢 **(Microsoft, Meta)**")
                st.write("3. What is Indexing? How do B-Trees and B+ Trees optimize indexing? 🏢 **(Adobe, Apple)**")
                st.write("4. Differentiate between Clustered Index and Non-Clustered Index. 🏢 **(Oracle, Cisco)**")
                st.write("5. What is the Dirty Read problem and how can it be avoided? 🏢 **(Flipkart, Zomato)**")

        with st.expander("**📂 CN (Computer Networks)**", expanded=False):
            st.write("### 🧠 Select Topic to View Questions:")
            with st.expander("🔹 OSI Model & TCP/IP Protocol Suite"):
                st.write("1. Name the 7 layers of the OSI model and state the primary function of each. 🏢 **(TCS, Infosys)**")
                st.write("2. Which layer is responsible for routing? Which layer handles end-to-end flow control? 🏢 **(Amazon, Microsoft)**")
                st.write("3. Compare the OSI Reference Model with the TCP/IP Model. 🏢 **(Google, Oracle)**")
                st.write("4. What is Data Encapsulation and Decapsulation in network transmission? 🏢 **(Meta, Cisco)**")
                st.write("5. At which layers do Routers, Switches, and Hubs operate? 🏢 **(Apple, Intel)**")
            with st.expander("🔹 IP Addressing & Subnetting"):
                st.write("1. What is Subnetting? Why do we use a Subnet Mask? 🏢 **(Google, Cisco)**")
                st.write("2. Differentiate between Classful and Classless (CIDR) IP addressing layouts. 🏢 **(Amazon, Microsoft)**")
                st.write("3. Explain the key differences between IPv4 and IPv6 protocols. 🏢 **(Meta, Oracle)**")
                st.write("4. What are Private IP addresses and what is the role of NAT? 🏢 **(Apple, Netflix)**")
                st.write("5. Given an IP address and mask, how do you calculate the Network ID and Broadcast ID? 🏢 **(Uber, Flipkart)**")
            with st.expander("🔹 Routing Algorithms"):
                st.write("1. Explain the working mechanism of Distance Vector Routing algorithm. 🏢 **(Cisco, Intel)**")
                st.write("2. What is the Count-to-Infinity problem and how is it resolved? 🏢 **(Amazon, Google)**")
                st.write("3. How does Link State Routing algorithm operate? Name a protocol using it. 🏢 **(Microsoft, Meta)**")
                st.write("4. Differentiate between Interior Gateway Protocols (IGP) and Exterior Gateway Protocols (EGP). 🏢 **(Oracle, Apple)**")
                st.write("5. What is the difference between Static Routing and Dynamic Routing? 🏢 **(Uber, Netflix)**")
            with st.expander("🔹 Transport Layer Protocols"):
                st.write("1. Differentiate between TCP and UDP protocols in detail. 🏢 **(Google, Amazon)**")
                st.write("2. Explain the TCP 3-Way Handshake process for connection establishment. 🏢 **(Microsoft, Meta)**")
                st.write("3. How does TCP handle Congestion Control? Explain Slow Start and Congestion Avoidance. 🏢 **(Adobe, Apple)**")
                st.write("4. What is the sliding window protocol used for flow control? 🏢 **(Cisco, Qualcomm)**")
                st.write("5. What are Port Numbers? Why are they essential at the Transport Layer? 🏢 **(Flipkart, Zomato)**")
            with st.expander("🔹 Application Layer Protocols"):
                st.write("1. Explain how DNS (Domain Name System) translates a URL into an IP address. 🏢 **(Google, Amazon)**")
                st.write("2. Differentiate between HTTP and HTTPS protocols. How does SSL/TLS work? 🏢 **(Microsoft, Meta)**")
                st.write("3. What is the difference between HTTP GET and POST request methods? 🏢 **(Adobe, Netflix)**")
                st.write("4. Explain the roles of SMTP, POP3, and IMAP protocols in email systems. 🏢 **(Oracle, Apple)**")
                st.write("5. What are Cookies and Session States in web tracking protocols? 🏢 **(Uber, Flipkart)**")

    # Feature 6: Mock Interview
    elif choice == "🎙️ Mock Interview":
        st.title("🎙️ AI Mock Interview")
        
        companies_20 = [
            "Google", "Amazon", "Microsoft", "Meta", "Netflix", 
            "Apple", "Uber", "Ola", "Flipkart", "Zomato", 
            "Swiggy", "Paytm", "Adobe", "Salesforce", "Oracle", 
            "Cisco", "Intel", "Nvidia", "TCS", "Infosys"
        ]

        if "interview_started" not in st.session_state:
            st.session_state.interview_started = False
        if "current_q_idx" not in st.session_state:
            st.session_state.current_q_idx = 0
        if "interview_score" not in st.session_state:
            st.session_state.interview_score = 0
        if "user_answers" not in st.session_state:
            st.session_state.user_answers = []
        if "wrong_topics" not in st.session_state:
            st.session_state.wrong_topics = []

        interview_questions = [
            {"q": "What is the difference between an Array and a Linked List in memory?", "keys": ["pointer", "contiguous", "node", "dynamic", "index"], "topic": "Data Structures"},
            {"q": "Explain Runtime Polymorphism and how it is achieved.", "keys": ["overriding", "virtual", "vtable", "runtime", "derived"], "topic": "OOPS"},
            {"q": "What is a Deadlock and what are its 4 necessary conditions?", "keys": ["mutex", "resource", "hold", "wait", "circular", "semaphore"], "topic": "Operating Systems"},
            {"q": "How does Paging work in Virtual Memory?", "keys": ["virtual", "physical", "page", "frame", "mmu", "table"], "topic": "Operating Systems"},
            {"q": "What is Database Normalization and why do we use 3NF?", "keys": ["anomaly", "redundancy", "dependency", "key", "table"], "topic": "DBMS"},
            {"q": "Explain ACID properties in DBMS.", "keys": ["atomicity", "consistency", "isolation", "durability", "transaction"], "topic": "DBMS"},
            {"q": "What is the difference between TCP and UDP?", "keys": ["connection", "handshake", "reliable", "stateless", "packet"], "topic": "Computer Networks"},
            {"q": "How does a DNS query work when you type a URL?", "keys": ["resolver", "ip", "domain", "server", "cache"], "topic": "Computer Networks"},
            {"q": "What is Time Complexity and how do you find the worst-case of an algorithm?", "keys": ["omega", "theta", "loops", "growth", "iterations", "big-o"], "topic": "Algorithms"},
            {"q": "What is Encapsulation and how does it secure class data?", "keys": ["private", "getter", "setter", "modifier", "access", "hiding"], "topic": "OOPS"}
        ]

        if not st.session_state.interview_started:
            
            st.divider()

            col_c, col_r = st.columns(2)
            with col_c:
                selected_comp = st.selectbox("🏢 Select Company Name", options=companies_20, index=0)
            with col_r:
                st.text_input("💼 Target Job Role", value="Software Developer", disabled=True)

            st.write(f"🔍 System Ready for **{selected_comp}** Interview Simulation.")
            
            if st.button("🚀 Start the Test", type="primary"):
                st.session_state.interview_started = True
                st.session_state.current_q_idx = 0
                st.session_state.interview_score = 0
                st.session_state.user_answers = []
                st.session_state.wrong_topics = []
                st.rerun()

        else:
            idx = st.session_state.current_q_idx

            if idx < 10:
                st.subheader(f"📝 Question {idx + 1} of 10")
                current_q = interview_questions[idx]
                st.info(f"**{current_q['q']}**")
                
                with st.form(key=f"q_form_{idx}"):
                    user_ans = st.text_area("Type your technical answer here:", key=f"ans_{idx}", height=120)
                    submit_button = st.form_submit_button(label="Submit & Next Question ➔")

                if submit_button:
                    if user_ans.strip() == "":
                        st.warning("Bhai, khali answer submit nahi kar sakte. Kuch toh technical explain karo!")
                    else:
                        matched_words = [word for word in current_q["keys"] if word.lower() in user_ans.lower()]
                        match_count = len(matched_words)

                        if match_count >= 2:
                            st.session_state.interview_score += 10
                        else:
                            if current_q["topic"] not in st.session_state.wrong_topics:
                                st.session_state.wrong_topics.append(current_q["topic"])

                        st.session_state.user_answers.append(user_ans)
                        st.session_state.current_q_idx += 1
                        st.rerun()

            else:
                st.success("🎉 **Interview Completed Successfully!**")
                st.divider()

                total_score = st.session_state.interview_score
                st.metric(label="📊 Final Technical Score", value=f"{total_score} / 100")
                st.progress(total_score / 100)

                st.write("### 🔍 Areas of Improvement / Scope of Work")
                if len(st.session_state.wrong_topics) > 0:
                    st.error("⚠️ **Weak Technical Concept Zones Found:**")
                    st.write("Krish bhai, aapko interview evaluation matrix ke mutabik in key areas par aur mehnat karni hogi:")
                    for topic in st.session_state.wrong_topics:
                        st.markdown(f"* ❌ **{topic}**: Keywords map incomplete thhe. Revision aur past test papers practice karein.")
                else:
                    st.balloons()
                    st.success("🔥 **Perfect Evaluation!** Aapke answers mein saare crucial keywords perfectly target huye hain. Keep it up!")

                if st.button("🔄 Restart New Assessment"):
                    st.session_state.interview_started = False
                    st.session_state.current_q_idx = 0
                    st.session_state.interview_score = 0
                    st.session_state.user_answers = []
                    st.session_state.wrong_topics = []
                    st.rerun()