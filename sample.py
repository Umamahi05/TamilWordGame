import flet as ft
import random
import json
import os

# Your Data

def main(page: ft.Page):
    # This line tells the app to look in your 'assets' folder
    page.assets_dir = "assets"

    # 1. Get the folder where this script (sample.py) is located
    base_path = os.path.dirname(__file__)
    
    # 2. Join it with the relative path to your json file
    json_path = os.path.join(base_path, "assets", "words.json")

    # 3. Open using the full path
    try:
        with open(json_path, "r", encoding="utf-8") as f:
            quiz_data = json.load(f)
    except FileNotFoundError:
        # This helps you debug exactly where it's looking
        print(f"Error: Could not find file at {json_path}")
        quiz_data = {}

    page.title = "Tamil Word Master"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.scroll = "adaptive"


    # State variables
    words = list(quiz_data.keys())
    random.shuffle(words)
    state = {"index": 0, "score": 0}

    # UI Elements
    question_text = ft.Text("", size=35, weight="bold", color="blue")
    score_text = ft.Text("Score: 0", size=20)
    options_column = ft.Column(horizontal_alignment=ft.CrossAxisAlignment.CENTER)

    def next_question():
        if state["index"] < len(words):
            current_word = words[state["index"]]
            correct_answer = quiz_data[current_word]
            
            # Create Options
            wrong_answers = random.sample([v for v in quiz_data.values() if v != correct_answer], 3)
            options = wrong_answers + [correct_answer]
            random.shuffle(options)

            question_text.value = f"Meaning of: {current_word}"
            options_column.controls.clear()
            
            for opt in options:
                options_column.controls.append(
                    ft.Button(
                        content=ft.Text(opt), 
                        width=250, 
                        on_click=lambda e, val=opt: check_answer(val)
                    )
                )
            #page.update()
        else:
            show_final_score()

    def check_answer(selected):
        correct = quiz_data[words[state["index"]]]
        if selected == correct:
            state["score"] += 1
        
        state["index"] += 1
        score_text.value = f"Score: {state['score']}"
        next_question()

    def show_final_score():
        page.clean()
        page.add(
            ft.Text("Game Over!", size=40),
            ft.Text(f"Final Score: {state['score']}/{len(words)}", size=30),
            ft.Button("Play Again", on_click=lambda _: main(page))
        )

    page.add(score_text, question_text, options_column)
    next_question()

#ft.run(main) - Change 1 moving from standalone to WebApp: CODE WBAPP
#ft.app(target=main, view=ft.AppView.WEB_BROWSER)

if __name__ == "__main__":
    ft.app(
        target=main, 
        view=ft.AppView.WEB_BROWSER, 
        port=int(os.getenv("PORT", 8502)) # Uses Railway's port or 8502 locally
    )
