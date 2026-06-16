import tkinter as tk
from transformers import AutoTokenizer, AutoModelForCausalLM
import threading

heart_model_path = r"D:\\DECASQUARE\\hms_lm"
ir_model_path = r"D:\\DECASQUARE\\ir_lm\\ir_lm"

print("Loading Heart Rate Model...")

heart_tokenizer = AutoTokenizer.from_pretrained(heart_model_path)
heart_model = AutoModelForCausalLM.from_pretrained(heart_model_path)

print("Heart Rate Model Loaded")
print("Loading IR Model...")

ir_tokenizer = AutoTokenizer.from_pretrained(ir_model_path)
ir_model = AutoModelForCausalLM.from_pretrained(ir_model_path)

print("IR Model Loaded Successfully")

root = tk.Tk()

root.title("AI Powered Health Monitoring System")
root.geometry("1200x720")
root.configure(bg="black")

title_label = tk.Label(
    root,
    text="DECASQUARE",
    fg="white",
    bg="black",
    font=("Segoe UI", 24, "bold")
)

title_label.pack(pady=10)

canvas = tk.Canvas(
    root,
    width=1100,
    height=180,
    bg="black",
    highlightthickness=0
)

canvas.pack()

points = []
x = 0

def animate_ecg():

    global x

    canvas.delete("all")

    center_y = 90

    if x < 1100:

        if x % 120 < 10:
            y = center_y - 20

        elif x % 120 < 20:
            y = center_y + 40

        elif x % 120 < 30:
            y = center_y - 70

        elif x % 120 < 40:
            y = center_y + 10

        else:
            y = center_y

        points.append((x, y))

        x += 5

    else:
        x = 0
        points.clear()

    for i in range(len(points) - 1):

        canvas.create_line(
            points[i][0],
            points[i][1],
            points[i + 1][0],
            points[i + 1][1],
            fill="#00cc99",
            width=3
        )

    root.after(35, animate_ecg)

animate_ecg()

response_box = tk.Text(
    root,
    width=110,
    height=15,
    font=("Consolas", 12),
    bg="#0d0d0d",
    fg="white",
    insertbackground="white",
    relief="flat",
    wrap=tk.WORD
)

response_box.pack(pady=15)

response_box.insert(
    tk.END,
    "\nAI HEALTH SYSTEM READY...\n"
)

input_frame = tk.Frame(root, bg="black")
input_frame.pack(pady=10)

heart_label = tk.Label(
    input_frame,
    text="Heart Rate",
    fg="white",
    bg="black",
    font=("Segoe UI", 12, "bold")
)

heart_label.grid(row=0, column=0, padx=20)

heart_entry = tk.Entry(
    input_frame,
    width=20,
    font=("Segoe UI", 13),
    bg="#1a1a1a",
    fg="white",
    insertbackground="white",
    relief="flat"
)

heart_entry.grid(row=1, column=0, padx=20, ipady=7)

ir_label = tk.Label(
    input_frame,
    text="IR Value",
    fg="white",
    bg="black",
    font=("Segoe UI", 12, "bold")
)

ir_label.grid(row=0, column=1, padx=20)

ir_entry = tk.Entry(
    input_frame,
    width=20,
    font=("Segoe UI", 13),
    bg="#1a1a1a",
    fg="white",
    insertbackground="white",
    relief="flat"
)

ir_entry.grid(row=1, column=1, padx=20, ipady=7)

def run_analysis():

    heart_rate = heart_entry.get()
    ir_value = ir_entry.get()

    response_box.delete(1.0, tk.END)

    if heart_rate == "" or ir_value == "":

        response_box.insert(
            tk.END,
            "\nPlease Enter Heart Rate And IR Value"
        )

        return

    try:

        heart_prompt = f"Heart Rate: {heart_rate}"

        heart_inputs = heart_tokenizer(
            heart_prompt,
            return_tensors="pt"
        )

        heart_outputs = heart_model.generate(
            **heart_inputs,
            max_length=200
        )

        heart_result = heart_tokenizer.decode(
            heart_outputs[0],
            skip_special_tokens=True
        )

        ir_prompt = f"IR Value: {ir_value}"

        ir_inputs = ir_tokenizer(
            ir_prompt,
            return_tensors="pt"
        )

        ir_outputs = ir_model.generate(
            **ir_inputs,
            max_length=200
        )

        ir_result = ir_tokenizer.decode(
            ir_outputs[0],
            skip_special_tokens=True
        )

        final_report = f"""
_____________________________________________________________________________________________________________________________________________

HEART RATE INPUT:
{heart_rate} BPM

HEART RATE ANALYSIS:
{heart_result}

_____________________________________________________________________________________________________________________________________________

IR VALUE INPUT:
{ir_value}

IR ANALYSIS:
{ir_result}

"""

        response_box.insert(
            tk.END,
            final_report
        )

    except Exception as e:

        response_box.insert(
            tk.END,
            f"\nERROR:\n{str(e)}"
        )

def analyze():

    threading.Thread(
        target=run_analysis
    ).start()

analyze_btn = tk.Button(
    input_frame,
    text="ANALYZE",
    command=analyze,
    bg="#00CC99",
    fg="black",
    font=("Segoe UI", 13, "bold"),
    relief="flat",
    padx=25,
    pady=7
)

analyze_btn.grid(row=1, column=2, padx=20)

root.bind(
    "<Return>",
    lambda event: analyze()
)

footer = tk.Label(
    root,
    text="AI + Embedded System",
    fg="gray",
    bg="black",
    font=("Segoe UI", 10)
)

footer.pack(side="bottom", pady=10)

root.mainloop()