# Step 1 of the Fashion Studio: turn a garment and an aesthetic into a sentence.

garment = input("What garment is it? ")
aesthetic = input("Which aesthetic: editorial, luxury, streetwear, or minimal? ")

sentence = "A " + aesthetic + " fashion photo of a " + garment + "."
print(sentence)

pose = input("what pose: standing, walking or seated? ")
print("Pose: "+ pose +".")

if aesthetic == "luxury":
    print("Tip: add warm light and gold accents.")
else:
    print("Tip: keep the lighting clean and neutral.")
