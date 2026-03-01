import customtkinter as ctk
from tkinter import messagebox
import numpy as np
import joblib
import warnings

# Warnings ko hide karne ke liye
warnings.filterwarnings('ignore')

# 🎨 Setup Classical Premium Dark-Green Theme (For Healthcare)
ctk.set_appearance_mode("dark")  
ctk.set_default_color_theme("green")  

class HeartDiseaseApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # 1. Project Name & Maximize Window
        self.title("Heart Disease Prediction System")
        self.after(0, lambda: self.state('zoomed')) # Screen maximize karne ke liye
        self.configure(fg_color="#0b0f19") # Deep dark-blue/black background

        # Try loading the saved Model & Scaler
        try:
            self.model = joblib.load('heart_model.pkl')
            self.scaler = joblib.load('heart_scaler.pkl')
            self.model_loaded = True
        except Exception as e:
            self.model_loaded = False
            messagebox.showwarning("System Alert", "heart_model.pkl ya heart_scaler.pkl nahi mili! Pehle jupyter file run karein.")

        # --- CENTERED MAIN CONTAINER ---
        self.main_container = ctk.CTkFrame(self, fg_color="#131926", corner_radius=20, border_width=1, border_color="#1f2937")
        self.main_container.place(relx=0.5, rely=0.5, anchor="center")

        # 2. Header Section
        self.header_frame = ctk.CTkFrame(self.main_container, fg_color="transparent")
        self.header_frame.pack(pady=(30, 10), padx=50, fill="x")

        self.title_label = ctk.CTkLabel(self.header_frame, text="Heart Disease Prediction System", 
                                        font=ctk.CTkFont(family="Helvetica", size=32, weight="bold"), text_color="#10b981")
        self.title_label.pack()

        self.subtitle_label = ctk.CTkLabel(self.header_frame, text="Clinical Data Analysis Dashboard", 
                                           font=ctk.CTkFont(family="Helvetica", size=16), text_color="#9ca3af")
        self.subtitle_label.pack(pady=(5,0))

        # 3. Input Section (Grid Layout for 13 Features)
        self.input_frame = ctk.CTkFrame(self.main_container, fg_color="transparent")
        self.input_frame.pack(pady=20, padx=40)

        # 13 Features from your Dataset
        self.feature_names = [
            'Age (Years)', 'Sex (1=Male, 0=Female)', 'Chest Pain Type (0-3)', 
            'Resting Blood Pressure (mm Hg)', 'Serum Cholestoral (mg/dl)', 'Fasting Blood Sugar > 120 (1=Yes)', 
            'Resting ECG Results (0-2)', 'Maximum Heart Rate Achieved', 'Exercise Induced Angina (1=Yes)', 
            'ST Depression (Oldpeak)', 'Slope of ST Segment (0-2)', 'Major Vessels (0-3)', 
            'Thalassemia (0=Norm, 1=Fixed, 2=Revers)'
        ]
        
        self.entries = [] 

        # Creating a beautiful 2-column grid
        for i, feature in enumerate(self.feature_names):
            row = i // 2
            col = (i % 2) * 2
            
            lbl = ctk.CTkLabel(self.input_frame, text=feature, width=220, anchor="w", font=ctk.CTkFont(size=14))
            lbl.grid(row=row, column=col, padx=(10, 5), pady=12)
            
            ent = ctk.CTkEntry(self.input_frame, placeholder_text="0.0", width=120, justify="center",
                               fg_color="#1f2937", border_color="#374151")
            ent.grid(row=row, column=col+1, padx=(5, 30), pady=12)
            self.entries.append(ent)

        # 4. Buttons Section (Predict & Exit)
        self.button_frame = ctk.CTkFrame(self.main_container, fg_color="transparent")
        self.button_frame.pack(pady=(10, 20))

        self.predict_btn = ctk.CTkButton(self.button_frame, text="Run Prediction Model", 
                                         font=ctk.CTkFont(size=16, weight="bold"), 
                                         height=50, width=250, corner_radius=8,
                                         fg_color="#059669", hover_color="#047857",
                                         command=self.predict_disease)
        self.predict_btn.pack(side="left", padx=15)

        self.exit_btn = ctk.CTkButton(self.button_frame, text="Exit System", 
                                      font=ctk.CTkFont(size=16, weight="bold"), 
                                      height=50, width=150, corner_radius=8,
                                      fg_color="#ef4444", hover_color="#b91c1c",
                                      command=self.destroy) 
        self.exit_btn.pack(side="left", padx=15)

        # 5. Result Display Panel
        self.result_frame = ctk.CTkFrame(self.main_container, corner_radius=10, fg_color="#0b0f19")
        self.result_frame.pack(pady=(0, 30), padx=40, fill="x")

        self.result_label = ctk.CTkLabel(self.result_frame, text="Awaiting Patient Data...", 
                                         font=ctk.CTkFont(size=22, weight="bold"), 
                                         text_color="#9ca3af", pady=20)
        self.result_label.pack()

    def predict_disease(self):
        if not self.model_loaded:
            messagebox.showerror("System Error", "AI Model is offline. Missing .pkl files.")
            return

        try:
            # Get values from entries
            input_values = []
            for entry in self.entries:
                val = entry.get()
                if val == "":
                    raise ValueError("Empty Field")
                input_values.append(float(val))

            # 🛠️ PROFESSIONAL LOGIC: Scaling Before Prediction!
            input_array = np.array(input_values).reshape(1, -1)
            scaled_input = self.scaler.transform(input_array)
            
            # Predict
            prediction = self.model.predict(scaled_input)

            # Update UI based on Heart target (1 = Defective/Risk, 0 = Healthy)
            if prediction[0] == 1:
                self.result_label.configure(text="⚠️ Alert: High Risk of Heart Disease Detected", 
                                            text_color="#ef4444") # Red for Danger
            else:
                self.result_label.configure(text="✅ Clear: Patient is Healthy", 
                                            text_color="#10b981") # Green for Safe
                
        except ValueError:
            messagebox.showerror("Validation Error", "Please fill ALL 13 fields with valid numbers.")
        except Exception as e:
            messagebox.showerror("Processing Error", f"An unexpected error occurred: {str(e)}")

if __name__ == "__main__":
    app = HeartDiseaseApp()
    app.mainloop()