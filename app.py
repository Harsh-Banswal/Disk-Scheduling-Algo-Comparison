import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import random


st.set_page_config(
    page_title="Disk Scheduling Simulator",
    page_icon="💽",
    layout="wide",
    initial_sidebar_state="expanded"
)


st.markdown("""
<style>
    .main {
        background-color: #0e1117;
    }
    h1, h2, h3 {
        font-family: 'Inter', sans-serif;
        color: #fafafa;
    }
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        font-weight: bold;
        background: linear-gradient(45deg, #FF4B4B, #FF914D);
        border: none;
        color: white;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(255, 75, 75, 0.3);
    }
    .metric-card {
        background-color: #262730;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #41424C;
        text-align: center;
    }
    .metric-value {
        font-size: 24px;
        font-weight: bold;
        color: #FF4B4B;
    }
    .metric-label {
        font-size: 14px;
        color: #A3A8B8;
    }
</style>
""", unsafe_allow_html=True)



def FCFS(arr, head):
    seek = 0
    path = [head]
    cur = head
    for x in arr:
        path.append(x)
        seek += abs(x - cur)
        cur = x
    return seek, path

def SSTF(arr, head):
    n = len(arr)
    if n == 0: return 0, []
    done = [False] * n
    path = [head]
    seek = 0
    cur = head
    for _ in range(n):
        best = -1
        min_dist = float('inf')
        for i in range(n):
            if not done[i]:
                dist = abs(arr[i] - cur)
                if dist < min_dist:
                    min_dist = dist
                    best = i
        if best == -1: break
        done[best] = True
        seek += min_dist
        cur = arr[best]
        path.append(cur)
    return seek, path

def LOOK(arr, head, d, size):
    seek = 0
    path = []
    l = [x for x in arr if x < head]
    r = [x for x in arr if x >= head]
    l.sort()
    r.sort()
    
    path.append(head)
    cur = head
    
    if d == "left":

        for x in reversed(l):
            path.append(x)
            seek += abs(x - cur)
            cur = x
        for x in r:
            path.append(x)
            seek += abs(x - cur)
            cur = x
    else:

        for x in r:
            path.append(x)
            seek += abs(x - cur)
            cur = x
        for x in reversed(l):
            path.append(x)
            seek += abs(x - cur)
            cur = x
    return seek, path

def SCAN(arr, head, d, size):
    seek = 0
    path = []
    l = [x for x in arr if x < head]
    r = [x for x in arr if x >= head]
    l.sort()
    r.sort()
    
    path.append(head)
    cur = head
    
    if d == "left":
        l.append(0)
        l.sort()
        for x in reversed(l):
            path.append(x)
            seek += abs(x - cur)
            cur = x
        for x in r:
            path.append(x)
            seek += abs(x - cur)
            cur = x
    else:
        r.append(size - 1)
        r.sort()
        for x in r:
            path.append(x)
            seek += abs(x - cur)
            cur = x
        for x in reversed(l):
            path.append(x)
            seek += abs(x - cur)
            cur = x
    return seek, path

def CSCAN(arr, head, size):
    seek = 0
    path = []
    l = [x for x in arr if x < head]
    r = [x for x in arr if x >= head]
    l.sort()
    r.sort()
    
    path.append(head)
    cur = head
    

    
    for x in r:
        path.append(x)
        seek += abs(x - cur)
        cur = x
    
    if l:

        seek += abs((size - 1) - cur)
        path.append(size - 1)
        cur = size - 1
        
        seek += (size - 1)
        cur = 0
        path.append(0)
        

        
        cur = l[0]

        
        for x in l:
            if x != 0:
                path.append(x)
                seek += abs(x - cur)
                cur = x
                
    return seek, path

def CLOOK(arr, head, size):
    seek = 0
    path = []
    l = [x for x in arr if x < head]
    r = [x for x in arr if x >= head]
    l.sort()
    r.sort()
    
    path.append(head)
    cur = head
    
    for x in r:
        path.append(x)
        seek += abs(x - cur)
        cur = x
        
    if l:

        seek += abs(cur - l[0])
        cur = l[0]
        
        for x in l:
            path.append(x)
            seek += abs(x - cur)
            cur = x
            
    return seek, path



st.title("💽 Disk Scheduling Algorithms Visualizer")
st.markdown("Explore and compare how different disk scheduling algorithms optimize data retrieval.")

with st.sidebar:
    st.header("⚙ Configuration")
    
    disk_size = st.number_input("Disk Size (Tracks)", min_value=10, value=200, step=10)
    
    st.subheader("Request Queue")
    gen_mode = st.radio("Input Mode", ["Manual", "Random"], horizontal=True)
    
    if gen_mode == "Random":
        num_req = st.slider("Number of Requests", 3, 50, 8)
        if st.button("Generate Random Queue"):
            rand_req = random.sample(range(0, disk_size), num_req)
            st.session_state.requests = " ".join(map(str, rand_req))
        
        req_input = st.text_input("Requests (Space separated)", value=st.session_state.get('requests', '98 183 37 122 14 124 65 67'))
    else:
        req_input = st.text_input("Requests (Space separated)", value="98 183 37 122 14 124 65 67")
        
    try:
        requests = list(map(int, req_input.strip().split()))
    except:
        st.error("Invalid input! Please enter numbers separated by spaces.")
        requests = []

    head_pos = st.slider("Initial Head Position", 0, disk_size-1, 53)
    direction = st.selectbox("Direction", ["Right (Increasing)", "Left (Decreasing)"])
    direction_val = "right" if "Right" in direction else "left"

    st.markdown("---")
    st.markdown("### Selected Algorithms")
    algos = ["FCFS", "SSTF", "LOOK", "SCAN", "C-SCAN", "C-LOOK"]
    selected_algos = []
    for algo in algos:
        if st.checkbox(algo, value=True):
            selected_algos.append(algo)

if not requests:
    st.warning("Please enter a valid request queue.")
    st.stop()



results = []
paths = {}

if "FCFS" in selected_algos:
    s, p = FCFS(requests, head_pos)
    results.append({"Algorithm": "FCFS", "Seek": s, "Path": p})
    paths["FCFS"] = p

if "SSTF" in selected_algos:
    s, p = SSTF(requests, head_pos)
    results.append({"Algorithm": "SSTF", "Seek": s, "Path": p})
    paths["SSTF"] = p

if "LOOK" in selected_algos:
    s, p = LOOK(requests, head_pos, direction_val, disk_size)
    results.append({"Algorithm": "LOOK", "Seek": s, "Path": p})
    paths["LOOK"] = p

if "SCAN" in selected_algos:
    s, p = SCAN(requests, head_pos, direction_val, disk_size)
    results.append({"Algorithm": "SCAN", "Seek": s, "Path": p})
    paths["SCAN"] = p

if "C-SCAN" in selected_algos:
    s, p = CSCAN(requests, head_pos, disk_size)
    results.append({"Algorithm": "C-SCAN", "Seek": s, "Path": p})
    paths["C-SCAN"] = p

if "C-LOOK" in selected_algos:
    s, p = CLOOK(requests, head_pos, disk_size)
    results.append({"Algorithm": "C-LOOK", "Seek": s, "Path": p})
    paths["C-LOOK"] = p

if not results:
    st.info("Select at least one algorithm to see results.")
    st.stop()

df_res = pd.DataFrame(results)
df_res["Avg Seek"] = df_res["Seek"] / len(requests)
df_res["Throughput"] = len(requests) / df_res["Seek"]

best_algo = df_res.loc[df_res["Seek"].idxmin()]



col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📊 Performance Comparison")
    

    fig_bar = px.bar(
        df_res, 
        x="Algorithm", 
        y="Seek", 
        color="Algorithm",
        text="Seek",
        title="Total Seek Operations (Lower is Better)",
        color_discrete_sequence=px.colors.qualitative.Pastel
    )
    fig_bar.update_traces(textposition='outside')
    fig_bar.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        showlegend=False,
        height=400
    )
    st.plotly_chart(fig_bar, use_container_width=True)

with col2:
    st.subheader("🏆 Best Performer")
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Optimal Algorithm</div>
        <div class="metric-value">{best_algo['Algorithm']}</div>
        <div class="metric-label">Total Seek: {best_algo['Seek']}</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### Summary Table")
    st.dataframe(
        df_res[["Algorithm", "Seek", "Avg Seek", "Throughput"]].style.format({
            "Avg Seek": "{:.2f}",
            "Throughput": "{:.4f}"
        }),
        hide_index=True,
        use_container_width=True
    )

st.markdown("---")
st.subheader("📈 Head Movement Visualization")


tab1, tab2 = st.tabs(["Combined View", "Individual Views"])

with tab1:

    fig_line = go.Figure()
    
    for algo in selected_algos:
        path = paths[algo]
        steps = list(range(len(path)))
        
        fig_line.add_trace(go.Scatter(
            x=path, 
            y=steps, 
            mode='lines+markers+text',
            name=algo,
            text=path,
            textposition="top center",
            line=dict(width=3),
            marker=dict(size=8)
        ))

    fig_line.update_layout(
        title="Head Movement Path (Inverted Y-Axis: Time/Step flows downwards)",
        xaxis_title="Track Number",
        yaxis_title="Step Number",
        yaxis=dict(autorange="reversed"),
        xaxis=dict(range=[0, disk_size]),
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        height=600,
        hovermode="x unified"
    )
    st.plotly_chart(fig_line, use_container_width=True)

with tab2:

    cols = st.columns(2)
    for idx, algo in enumerate(selected_algos):
        path = paths[algo]
        steps = list(range(len(path)))
        
        fig_ind = go.Figure()
        fig_ind.add_trace(go.Scatter(
            x=path, 
            y=steps, 
            mode='lines+markers+text',
            name=algo,
            text=path,
            textposition="top right",
            line=dict(width=2, color='#FF4B4B'),
            marker=dict(size=8, color='#FF914D')
        ))
        
        fig_ind.update_layout(
            title=f"{algo} Movement",
            xaxis_title="Track",
            yaxis_title="Step",
            yaxis=dict(autorange="reversed"),
            xaxis=dict(range=[0, disk_size]),
            plot_bgcolor="rgba(255,255,255,0.05)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="white"),
            height=350,
            margin=dict(l=20, r=20, t=40, b=20)
        )
        
        with cols[idx % 2]:
            st.plotly_chart(fig_ind, use_container_width=True)