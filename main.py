from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import os
from attendance import AttendanceWindow
from student import StudentDetailsWindow
from train import train
from face_recognition import face_recognition
class FaceRecognitionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Recognition System")
        # Open in a maximized state for a responsive feel
        self.root.state('zoomed') 
        self.root.configure(bg="#F0F0F0")


        # --- Title Label ---
        title_lbl = Label(self.root, text="FACE RECOGNITION SYSTEM", font=("verdana", 35, "bold"), bg="darkslategray", fg="white")
        title_lbl.pack(side=TOP, fill=X)

        # --- Main Frame for content ---
        # REDUCED PADDING HERE TO MAKE THE FRAME BIGGER
        main_frame = Frame(self.root, bd=2, bg="white")
        main_frame.pack(expand=True, fill=BOTH, padx=15, pady=15) # Padding reduced to 10

        # --- Background Image ---
        self.bg_img_pil = Image.open(r"C:\projects\face-regonition\images\bg2.png")
        self.bg_photo = None
        
        self.bg_label = Label(main_frame)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        self.bg_label.bind("<Configure>", self.resize_background)

        # --- Button Styling ---
        button_size = 180
        font_style = ("Verdana", 14, "bold")

        # --- Create a frame to hold the buttons and center it ---
        button_frame = Frame(self.bg_label, bg=self.bg_label.cget('bg'))
        button_frame.place(relx=0.5, rely=0.5, anchor=CENTER)

        # --- Buttons ---
        # Row 0
        btn_face_rec = self.create_button(button_frame, r"C:\projects\face-regonition\images\face.png", "Face Detector", button_size, font_style, self.face_recognition)
        btn_face_rec.grid(row=0, column=0, padx=25, pady=25)


        btn_student = self.create_button(button_frame, r"C:\projects\face-regonition\images\studentdetails.png", "Student Details", button_size, font_style, self.student_details)
        btn_student.grid(row=0, column=1, padx=25, pady=25)

        btn_train = self.create_button(button_frame, r"C:\projects\face-regonition\images\train_data.png", "Train Data", button_size, font_style, self.train_data)
        btn_train.grid(row=0, column=2, padx=25, pady=25)

        btn_attendance = self.create_button(button_frame, r"C:\projects\face-regonition\images\attendance.png", "Attendance", button_size, font_style, self.attendance)
        btn_attendance.grid(row=0, column=3, padx=25, pady=25)

        # Row 1
        btn_photos = self.create_button(button_frame, r"C:\projects\face-regonition\images\photos.png", "Photos", button_size, font_style, self.photos)
        btn_photos.grid(row=1, column=0, padx=25, pady=25)

        btn_developer = self.create_button(button_frame, r"C:\projects\face-regonition\images\developer.png", "Developer", button_size, font_style, self.developer)
        btn_developer.grid(row=1, column=1, padx=25, pady=25)
        
        btn_help = self.create_button(button_frame, r"C:\projects\face-regonition\images\help.png", "Help Desk", button_size, font_style, self.help)
        btn_help.grid(row=1, column=2, padx=25, pady=25)

        btn_exit = self.create_button(button_frame, r"C:\projects\face-regonition\images\exit.png", "Exit", button_size, font_style, self.exit_app)
        btn_exit.grid(row=1, column=3, padx=25, pady=25)

    def create_button(self, parent, img_path, text, size, font, command):
        try:
            img = Image.open(img_path)
            img = img.resize((size, size), Image.LANCZOS)
            photo_img = ImageTk.PhotoImage(img)

            button = Button(parent, image=photo_img, text=text, font=font,
                            compound=TOP, command=command, cursor="hand2",
                            bg="darkslategray", fg="white", relief=RIDGE, bd=3,
                            pady=10)
            
            button.image = photo_img # Keep a reference!
            return button
        except FileNotFoundError:
            print(f"Error: Image not found at {img_path}")
            return Button(parent, text=f"{text}\n(Image not found)", font=font, command=command, width=20, height=10)

    def resize_background(self, event):
        new_width = event.width
        new_height = event.height
        
        resized_pil_img = self.bg_img_pil.resize((new_width, new_height), Image.LANCZOS)
        self.bg_photo = ImageTk.PhotoImage(resized_pil_img)
        self.bg_label.config(image=self.bg_photo)

    def attendance(self):
        self.new_window = Toplevel(self.root)
        self.app = AttendanceWindow(self.new_window)
   
    def train_data(self): print("Train Data clicked")
    def help(self): print("Help clicked")
    def developer(self): print("Developer clicked")
    def face_recognition(self):
        self.new_window=Toplevel(self.root)
        self.app=face_recognition(self.new_window)
    def photos(self):
        photo_dir = r"C:\projects\face-regonition\data"
        if os.path.exists(photo_dir): os.startfile(photo_dir)
        else: print(f"Directory not found: {photo_dir}")
    def exit_app(self): self.root.destroy()


    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = StudentDetailsWindow(self.new_window)

    def train_data(self):
        self.new_window=Toplevel(self.root)
        self.app=train(self.new_window)

    



if __name__ == "__main__":
    root = Tk()
    app = FaceRecognitionApp(root)
    root.mainloop()