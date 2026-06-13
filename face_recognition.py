from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector 
import cv2
import os
import numpy as np
from datetime import datetime     

class face_recognition:
    def __init__(self, root):
        self.root = root
        self.root.state('zoomed') 
        self.root.title("Face Recognition System")
        self.root.configure(bg="#F0F0F0")

        # Title
        title_lbl = Label(self.root, text="FACE RECOGNITION", font=("verdana", 35, "bold"), bg="darkslategray", fg="white")   
        title_lbl.pack(side=TOP, fill=X)

        # Top Image
        img_top = Image.open(r"C:\projects\face-regonition\images\face.png")
        img_top = img_top.resize((300, 300), Image.Resampling.LANCZOS)
        self.photoimg_top = ImageTk.PhotoImage(img_top)
        f_lbl = Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0, y=70, width=1600, height=500)

        # Button - Use only command, removed .bind to prevent double execution
        b1_1 = Button(self.root, text="RECOGNIZE", command=self.face_recog, cursor="hand2", font=("verdana", 30, "bold"), bg="darkslategray", fg="white")
        b1_1.place(x=600, y=600, width=400, height=70)

    def mark_attendance(self, i, r, n, d):
        file_path = r"C:\projects\face-regonition\attendance\attendance.csv"
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        # 1. Read existing data to check for today's duplicates
        existing_entries = []
        if os.path.exists(file_path):
            with open(file_path, "r", newline="") as f:
                existing_entries = f.readlines()

        # 2. Get current Date and Time
        now = datetime.now()
        date_string = now.strftime("%d/%m/%Y")
        time_string = now.strftime("%H:%M:%S")

        # 3. Check if student already marked for TODAY
        # We check if both the ID and the Date exist in the same line
        already_marked = False
        for line in existing_entries:
            if line.strip():
                parts = line.split(",")
                # parts[0] is ID, parts[5] is Date
                if len(parts) > 5:
                    if parts[0].strip() == str(i) and parts[5].strip() == date_string:
                        already_marked = True
                        break

        # 4. Write if not already marked
        if not already_marked:
            with open(file_path, "a", newline="") as f:
                # Add header if file is empty
                if os.stat(file_path).st_size == 0:
                    f.write("ID,Roll,Name,Department,Time,Date,Status\n")
                
                # Write the new attendance record
                f.write(f"{i},{r},{n},{d},{time_string},{date_string},Present\n")
                print(f"Attendance marked for: {n}") # Check your console for this!

    def face_recog(self):
        try:
            # 1. Load Classifiers
            faceCascade = cv2.CascadeClassifier(r"C:\projects\face-regonition\haarcascade_frontalface_default.xml")
            clf = cv2.face.LBPHFaceRecognizer_create()
            clf.read(r"C:\projects\face-regonition\classifier.xml")

            # 2. Connect to Database once
            conn = mysql.connector.connect(host="localhost", username="root", password="abhishek", database="face_recognizer")
            my_cursor = conn.cursor()

            video_capture = cv2.VideoCapture(0)

            while True:
                ret, img = video_capture.read()
                if not ret:
                    break
                
                gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                features = faceCascade.detectMultiScale(gray_image, 1.1, 10)

                for (x, y, w, h) in features:
                    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
                    id, predict = clf.predict(gray_image[y:y + h, x:x + w])
                    
                    # LBPH: Confidence is distance. Lower is better.
                    # Usually distance < 70-80 is a good match.
                    confidence = int(100 * (1 - predict / 300))

                    if confidence > 75:
                        # Fetch all details in one query using parameterized query
                        my_cursor.execute("SELECT Name, Roll, Dep FROM student WHERE Student_ID=%s", (id,))
                        row = my_cursor.fetchone()

                        if row:
                            n, r, d = row
                            cv2.putText(img, f"ID: {id}", (x, y - 75), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                            cv2.putText(img, f"Name: {n}", (x, y - 55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                            cv2.putText(img, f"Roll: {r}", (x, y - 35), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                            cv2.putText(img, f"Dept: {d}", (x, y - 15), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                            self.mark_attendance(id, r, n, d)
                        else:
                            cv2.putText(img, "ID not in DB", (x, y - 30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 2)
                    else:
                        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 2)
                        cv2.putText(img, "Unknown Face", (x, y - 30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 2)

                cv2.imshow("Face Recognition", img)

                if cv2.waitKey(1) == 13: # Enter Key
                    break

            video_capture.release()
            cv2.destroyAllWindows()
            conn.close()

        except Exception as e:
            messagebox.showerror("Error", f"Something went wrong: {str(e)}")

if __name__ == "__main__":
    root = Tk()
    obj = face_recognition(root)
    root.mainloop()