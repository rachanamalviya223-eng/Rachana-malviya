import time

def loading(text):
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(0.05)
    print()

print("\n✨✨✨ WELCOME TO MAGIC CALCULATOR ✨✨✨\n")
loading("🔄 Initializing calculator... Please wait...")
time.sleep(1)

# User input
num1 = float(input("\n🔢 Enter first number: "))
num2 = float(input("🔢 Enter second number: "))

print("\n🎯 Choose your magical operation:")
print("➕ 1. Addition")
print("➖ 2. Subtraction")
print("✖️ 3. Multiplication")
print("➗ 4. Division")

choice = input("\n👉 Enter your choice (1/2/3/4): ")

loading("\n✨ Casting calculation spell...")

# Calculator logic
if choice == '1':
    result = num1 + num2
    print(f"🧮 Result: {num1} + {num2} = {result}")

elif choice == '2':
    result = num1 - num2
    print(f"🧮 Result: {num1} - {num2} = {result}")

elif choice == '3':
    result = num1 * num2
    print(f"🧮 Result: {num1} × {num2} = {result}")

elif choice == '4':
    if num2 != 0:
        result = num1 / num2
        print(f"🧮 Result: {num1} ÷ {num2} = {result}")
    else:
        print("🚫 Oops! Division by zero is not allowed.")

else:
    print("❌ Invalid choice! Magic failed 😅")

print("\n🌈 Thank you for using Magic Calculator 🌈")
