# Face Recognition Attendance System

A modern desktop application built in Python using **Tkinter** and **OpenCV** to manage students, capture face datasets, train a model using local binary pattern histograms (LBPH), and track attendance automatically via real-time face detection.

---

## 🚀 Features

-   **Student Management**: Add, update, view, and delete student details stored in a MySQL database.
-   **Face Capturing**: Capture 100 face samples using a webcam to build a dataset for individual students.
-   **Model Training**: Train an LBPH Face Recognizer classifier model using OpenCV.
-   **Real-time Recognition & Attendance**: Detect faces via camera, identify matching students from the trained database, and automatically log attendance as "Present" in a CSV file.
-   **Attendance Dashboard**: View, edit, update, and export attendance logs directly from/to CSV files.

---

## 📁 Project Structure

-   `main.py`: Main landing page of the application containing navigation to student details, face detector, train module, and attendance log windows.
-   `student.py`: GUI module for student registration and details management. Includes dataset generator.
-   `train.py`: Module to train the LBPH model on captured face samples.
-   `face_recognition.py`: Performs real-time recognition using the webcam and registers attendance.
-   `attendance.py`: Dashboard to import, search, update, reset, and export attendance CSV files.
-   `data/`: Directory to store generated training face images.
-   `attendance/`: Directory where attendance CSV logs are stored.
-   `images/`: Contains UI background and button graphics.

---

## 🛠️ Prerequisites & Setup

### 1. Database Setup
The system uses MySQL to store student registration details. 
-   **Host**: `localhost`
-   **Username**: `root`
-   **Password**: `abhishek` (Update this in `student.py`, `train.py`, and `face_recognition.py` to match your SQL credentials)
-   **Database**: `face_recognizer`

Run the following SQL script to create the database and required tables:
```sql
CREATE DATABASE IF NOT EXISTS face_recognizer;
USE face_recognizer;

CREATE TABLE IF NOT EXISTS student (
    dep VARCHAR(100),
    course VARCHAR(100),
    year VARCHAR(100),
    semester VARCHAR(100),
    student_id VARCHAR(100) PRIMARY KEY,
    name VARCHAR(100),
    division VARCHAR(100),
    roll VARCHAR(100),
    gender VARCHAR(100),
    dob VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(100),
    address VARCHAR(150),
    teacher VARCHAR(100),
    photosample VARCHAR(50)
);
```

### 2. Virtual Environment & Dependencies Setup

We recommend running this project inside a Python virtual environment to avoid package dependency conflicts.

1.  **Activate virtual environment**:
    *   **Windows (PowerShell)**:
        ```powershell
        .venv\Scripts\Activate.ps1
        ```
    *   **Windows (CMD)**:
        ```cmd
        .venv\Scripts\activate.bat
        ```
    *   **Linux/macOS**:
        ```bash
        source .venv/bin/activate
        ```

2.  **Install requirements**:
    ```bash
    pip install -r requirements.txt
    ```

---

## 🎮 How to Run

1.  **Start the Application**:
    ```bash
    python main.py
    ```
2.  **Add Student Details**: Open the **Student Details** window, fill out the form, click **Save**, and select "Take Photo Sample" to register face data.
3.  **Train Dataset**: Click **Train Data** on the main dashboard to train the LBPH recognizer.
4.  **Detect Face & Mark Attendance**: Run the **Face Detector** module. The camera will launch, recognize registered students, and record their attendance in the CSV file.
5.  **View Attendance**: Open the **Attendance** dashboard, click **Import CSV**, select `attendance/attendance.csv`, edit any details if necessary, and export the file.
