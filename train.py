from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector 
import cv2
import os
import numpy as np


class train:
    def __init__(self, root):
        self.root = root
        self.root.state('zoomed') 
        self.root.title("Student Details Management System")
        self.root.configure(bg="#F0F0F0")
        title_lbl = Label(self.root, text="TRAIN DATA SET", font=("verdana", 35, "bold"), bg="darkslategray", fg="white")   
        title_lbl.pack(side=TOP, fill=X)

        img_top = Image.open(r"C:\projects\face-regonition\images\train_data2.png")
        img_top = img_top.resize((300,300), Image.Resampling.LANCZOS)
        self.photoimg_top = ImageTk.PhotoImage(img_top)
        f_lbl = Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0, y=70, width=1600, height=500)

        b1_1 = Button(self.root, text="TRAIN DATA", command=self.train_classifier,cursor="hand2", font=("verdana", 30, "bold"), bg="darkslategray", fg="white")
        b1_1.place(x=650, y=600, width=300, height=70)

        b1_1.bind("<Button>", self.train_classifier)

    def train_classifier(self, event=None):
        data_dir = (r"C:\projects\face-regonition\data")
        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]

        faces = []
        ids = []

        for image in path:
            img = Image.open(image).convert('L')  # convert to grayscale
            imageNp = np.array(img, 'uint8')
            id = int(os.path.split(image)[1].split('.')[1])

            faces.append(imageNp)
            ids.append(id)
            cv2.imshow("Training", imageNp)
            cv2.waitKey(1) == 13

        ids = np.array(ids)

        # Train the classifier and save
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)
        clf.write(r"C:\projects\face-regonition\classifier.xml")
        cv2.destroyAllWindows()
        messagebox.showinfo("Result", "Training Dataset Completed!", parent=self.root)

        




 







if __name__ == "__main__":
    root = Tk()
    obj = train(root)
    root.mainloop()