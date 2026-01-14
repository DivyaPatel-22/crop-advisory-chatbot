def chatbot_response(user_input):
    user_input = user_input.lower()

    # Soil-based responses
    if "black soil" in user_input:
        return "Black soil is suitable for crops like cotton, soybean, and groundnut."
    
    elif "sandy soil" in user_input:
        return "Sandy soil is suitable for groundnut, watermelon, and coconut."

    elif "red soil" in user_input:
        return "Red soil supports crops like millets, pulses, and groundnut."

    # Season-based responses
    elif "rainy" in user_input or "monsoon" in user_input:
        return "Rainy season crops include paddy, maize, and cotton."

    elif "summer" in user_input:
        return "Summer crops include groundnut, millets, and vegetables."

    elif "winter" in user_input:
        return "Winter season crops include wheat, barley, and mustard."

    # Pest-related responses
    elif "pest" in user_input or "insect" in user_input:
        return "Use neem-based pesticides, crop rotation, and regular monitoring to control pests naturally."

    # Fertilizer-related responses
    elif "fertilizer" in user_input or "manure" in user_input:
        return "Use organic manure, compost, and balanced fertilizers to improve soil fertility."

    # Sustainability-related responses
    elif "sustainable" in user_input or "organic" in user_input:
        return "Sustainable farming includes crop rotation, organic fertilizers, and reduced chemical usage."

    # Yield-related responses
    elif "increase yield" in user_input or "productivity" in user_input:
        return "Crop yield can be increased by proper irrigation, soil testing, and pest management."

    else:
        return "Please ask about crop selection, soil type, season, pest control, or sustainable farming."
def main():
    print("🌱 Crop Advisory Chatbot (type 'exit' to quit)")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Chatbot: Thank you! Happy farming 🌾")
            break

        response = chatbot_response(user_input)
        print("Chatbot:", response)

if __name__ == "__main__":
    main()
