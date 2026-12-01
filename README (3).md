# 🚀 OS Resource Management & Performance Analyzer

### Operating Systems Laboratory — Capstone Project

**Student Name:** Gaurav Gupta 
**Roll Number:** 2401010279  
**Course:** Operating Systems  
**Technology:** Python 3 and Bash

---

## 📌 Project Overview

The OS Resource Management & Performance Analyzer is an integrated application developed using Python and Bash to simulate and analyze important Operating System resource-management techniques.

The project demonstrates CPU scheduling, memory management, deadlock avoidance, and disk scheduling algorithms. It also provides performance comparisons and input validation.

## 🎯 Project Objectives

- Understand CPU scheduling algorithms.
- Implement memory allocation strategies.
- Detect safe and unsafe system states.
- Simulate disk scheduling algorithms.
- Compare algorithm performance.
- Integrate Python and Bash into one application.

## ⚙️ Features

### 1. CPU Scheduling
- First Come First Served (FCFS)
- Shortest Job First (SJF)
- Shortest Remaining Time First (SRTF)
- Round Robin (RR)
- Priority Scheduling

### 2. Memory Management
- First Fit
- Best Fit
- Worst Fit

### 3. Deadlock Management
- Banker's Algorithm
- Safe State Detection
- Safe Sequence Generation

### 4. Disk Scheduling
- FCFS
- SSTF
- SCAN
- C-SCAN

### 5. Testing and Validation
- Invalid input detection
- Boundary condition testing
- Exception handling
- Performance analysis

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core application |
| Bash | Execution automation |
| Git | Version control |
| GitHub | Project hosting |

## 📂 Project Structure

```text
OS-Resource-Management-Simulator/
│
├── README.md
├── run.sh
├── main.py
│
├── modules/
│   ├── cpu_scheduling.py
│   ├── memory_management.py
│   ├── deadlock.py
│   └── disk_scheduling.py
│
├── tests/
│   └── test_algorithms.py
│
├── datasets/
│   └── sample_input.json
│
├── outputs/
│
└── docs/
    └── project_report.pdf
```

*Note: This is the suggested structure. Adjust it to match your actual source files.*

## 💻 Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/OS-Resource-Management-Simulator.git
```

### Step 2: Enter the Project Directory

```bash
cd OS-Resource-Management-Simulator
```

### Step 3: Run the Application

```bash
chmod +x run.sh
./run.sh
```

Alternatively:

```bash
python3 main.py
```

## 📊 Performance Analysis

The application evaluates algorithms using:

- Average Waiting Time
- Average Turnaround Time
- Page Faults
- Memory Allocation Success
- Safe and Unsafe States
- Total Disk Head Movement

## 🧪 Testing

Run the automated tests using:

```bash
python3 -m unittest discover -s tests -v
```

## 📸 Project Screenshots

Screenshots of application execution, algorithm outputs, and testing results will be added here.

## 📚 Learning Outcomes

- Understanding Operating System resource management.
- Practical implementation of scheduling algorithms.
- Understanding deadlock prevention and avoidance.
- Comparing memory and disk management strategies.
- Python and Bash integration.
- Software testing and documentation.

## 👨‍💻 Author

**Aman**  
**Roll Number: 2401010261**

Operating Systems Laboratory Capstone Project.

---

⭐ If you find this project useful, feel free to explore the source code and documentation.

**Made with Python and Bash.**
