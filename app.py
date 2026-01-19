def rag_retrieve():
    with open("guidelines.txt","r") as f:
        return f.read()

def check_bladder(image_quality):
    if image_quality.lower() == "high":
        return "AI Decision: Bladder is ready for ultrasound."
    elif image_quality.lower() == "medium":
        return "AI Decision: Bladder is partially ready. Please drink a bit more water."
    elif image_quality.lower() == "low":
        return "AI Decision: Bladder is not ready. Drink more water before scan."
    else:
        return "AI Decision: Invalid input. Enter Low, Medium, or High."

quality = input("Enter bladder image quality (Low / Medium / High): ")

output = check_bladder(quality)
print("\n" + output)