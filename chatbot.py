def load_data():
    with open("data/crop_data.txt", "r") as file:
        return file.read().lower()

def chatbot_response(user_input, knowledge):
    if "black soil" in user_input:
        return "Crops suitable for black soil are Cotton and Soybean."
    elif "sandy soil" in user_input:
        return "Crops suitable for sandy soil are Groundnut and Watermelon."
    elif "rainy" in user_input:
        return "Rainy season crops include Paddy and Maize."
    elif "pest" in user_input:
        return "Use neem-based pesticides and avoid excessive chemicals."
    else:
        return "Please ask about crop, soil, season, or pest control."

def main():
    print("Crop Advisory Chatbot (type 'exit' to quit)")
    knowledge = load_data()

    while True:
        user_input = input("You: ").lower()
        if user_input == "exit":
            print("Chatbot: Thank you! Happy farming 🌱")
            break
        response = chatbot_response(user_input, knowledge)
        print("Chatbot:", response)

if __name__ == "__main__":
    main()
