QUESTIONS = [
    {
        "q": "How do I keep a variable between reruns?",
        "gold": [
            "get-started/fundamentals/advanced-concepts.md#2",
            "develop/concepts/architecture/session-state.md#1",
        ],
    },
    {
        "q": "Which version Python to choose when deploy to Community Cloud?",
        "gold": [
            "deploy/community-cloud/deploy-your-app/deploy.md#2",
            "deploy/community-cloud/manage-your-app/upgrade-python.md#0",
        ],
    },
    {
        "q": "How Cloud find the 'requirement.txt' file?",
        "gold": [
            "deploy/community-cloud/deploy-your-app/app-dependencies.md#1",
            "deploy/community-cloud/deploy-your-app/file-organization.md#2",
        ],
    },
    {
        "q": "How to set up API key for my app on cloud?",
        "gold": [
            "deploy/community-cloud/deploy-your-app/secrets-management.md#2",
            "deploy/community-cloud/deploy-your-app/deploy.md#2",
        ],
    },
    {"q": "How Anthropic counts token?", "gold": []},
    {
        "q": "How st.cache_data differ with st.cache_resource?",
        "gold": [
            "get-started/fundamentals/advanced-concepts.md#1",
            "develop/concepts/architecture/caching.md#2",
        ],
    },
    {
        "q": "How to hide the errors details from the user?",
        "gold": [
            "develop/concepts/configuration/options.md#1",
            "deploy/community-cloud/status-and-limitations.md#6",
        ],
    },
    {
        "q": "How many private app I can used free?",
        "gold": [
            "deploy/community-cloud/share-your-app/_index.md#0",
            "deploy/community-cloud/share-your-app/indexability.md#3",
        ],
    },
    # --- Added 2026-12-10 (Day 27). Gold answers chosen by reading docs, before running search. ---
    # Week 6: when api-reference joins the corpus, re-check gold for group B
    # (st.download_button.md, st.connection.md, st.cache_data.md will be better answers).
    {
        "q": "Can my app have a night mode?",
        "group": "A",
        "gold": [
            "get-started/fundamentals/additional-features.md#1",
            "develop/concepts/architecture/app-chrome.md#1",
            "develop/concepts/configuration/theming.md#0",
        ],
    },
    {
        "q": "Can I show a table in Streamlit like Pandas?",
        "group": "A",
        "gold": [
            "develop/concepts/app-design/dataframes.md#0",
            "develop/concepts/app-design/dataframes.md#1",
            "get-started/fundamentals/main-concepts.md#3",
        ],
    },
    {
        "q": "Can my app handle many people chatting at the same time?",
        "group": "A",
        "gold": ["develop/concepts/app-design/multithreading.md#3"],
    },
    {
        "q": "What is st.download_button used for?",
        "group": "B",
        "gold": ["develop/concepts/app-design/dashboards.md#6"],
    },
    {
        "q": "How do I connect to Snowflake with st.connection?",
        "group": "B",
        "gold": ["develop/concepts/connections/connecting-to-data.md#2"],
    },
    {
        "q": "Do I need to set ttl for st.cache_data?",
        "group": "B",
        "gold": [
            "develop/concepts/app-design/performance.md#2",
            "develop/concepts/architecture/caching.md#2",
            "develop/concepts/architecture/caching.md#3",
        ],
    },
    {"q": "Which TypeScript version does Streamlit use?", "group": "C", "gold": []},
    {"q": "Thời tiết Hà Nội hôm nay thế nào?", "group": "C", "gold": []},
    {"q": "Tôi muốn biết cách kết nối với S3", "group": "D", "gold": []},
    {
        "q": "Tại sao tôi nên dùng Streamlit?",
        "group": "D",
        "gold": ["get-started/why-streamlit.md#0", "get-started/why-streamlit.md#3"],
    },
    {
        "q": "My app reloads a big CSV every time, how to make it faster and refresh when the file changes?",
        "group": "E",
        "gold": [
            "develop/concepts/architecture/caching.md#2",
            "develop/concepts/architecture/caching.md#3",
        ],
    },
    {
        "q": "Why should I use Streamlit?",
        "group": "E",
        "gold": ["get-started/why-streamlit.md#0", "get-started/why-streamlit.md#3"],
    },
]
