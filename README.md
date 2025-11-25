Disk Scheduling Algorithms Visualizer

A fully interactive **Streamlit web application** that visualizes and compares popular **Disk Scheduling Algorithms** used in operating systems.  
This tool helps students, educators, and engineers understand how different algorithms optimize disk head movement.



Features

Input Options
- Manual entry of disk request queue  
- Random request generation  
- Adjustable disk size  
- Change initial head position  
- Select movement direction (Left/Right)

Supported Algorithms
- **FCFS** (First Come First Serve)  
- **SSTF** (Shortest Seek Time First)  
- **LOOK**  
- **SCAN**  
- **C-SCAN**  
- **C-LOOK**

Visual Analytics
- Total seek time comparison (bar chart)
- Average seek time and throughput metrics
- Combined head movement path visualization
- Individual algorithm movement diagrams
- Automatic detection of the best-performing algorithm

UI Enhancements
- Dark themed interface  
- Custom CSS styling  
- Smooth animations and gradients



Technologies Used

- **Streamlit** – UI & web framework  
- **Plotly** – Interactive charts  
- **Pandas** – Data handling  



Installation

Clone the repository:
```bash
git clone https://github.com/yourusername/disk-scheduling-visualizer.git
cd disk-scheduling-visualizer
```

Install dependencies:
pip install -r requirements.txt


Run the Application

Start the app with:
streamlit run app.py (terminal)
