import ollama

def rozpoznaj_obraz(sciezka):
    print("Analizing image...")

    try:
        response = ollama.generate(
            model='openbmb/minicpm-v4.6',
            prompt = """
Identify the animal in the provided image. State the dominant fur color of this animal. Briefly describe the surroundings in one or two sentences. If you are not sure of the answer, write [Not certain].

You MUST write the response in the following format and nothing else:
1. Animal: [What animal is in the image?];
2. Fur color: [What is the dominant fur color?];
3. Surroundings: [What is in the animal's surroundings in the image?];
""",
            images=[sciezka],
            options={
                'temperature': 0.1,
                'top_p': 0.4
            }
        )

        print("\n--- Results ---")
        print(response.response)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    rozpoznaj_obraz('pies1.jpg')