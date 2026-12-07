
import random
import gradio as gr

quotes = [
    ("Believe in yourself and all that you are.", "Christian D. Larson"),
    ("Dream big and dare to fail.", "Norman Vaughan"),
    ("Success is the sum of small efforts.", "Robert Collier"),
    ("Never give up on your dreams.", "Unknown"),
    ("The future depends on what you do today.", "Mahatma Gandhi"),
    ("Great things take time.", "Unknown"),
    ("Learning never exhausts the mind.", "Leonardo da Vinci"),
    ("Stay positive and work hard.", "Unknown"),
    ("Every day is a new beginning.", "Unknown"),
    ("The secret of getting ahead is getting started.", "Mark Twain")
]

last_quote = None

def get_quote():
    global last_quote
    available_quotes = [q for q in quotes if q != last_quote]
    selected_quote = random.choice(available_quotes)
    last_quote = selected_quote
    quote, author = selected_quote
    return f"“{quote}”", f"— {author}"

with gr.Blocks(
    theme=gr.themes.Soft(),
    title="Random Quote Generator"
) as app:

    gr.Markdown("""
    # Random Quote Generator
    ### Get inspired with a new quote every time!
    """)

    quote_output = gr.Textbox(
        label="Your Inspirational Quote",
        lines=3,
        interactive=False
    )

    author_output = gr.Textbox(
        label="Author",
        interactive=False
    )

    new_quote_button = gr.Button(
        "New Quote",
        variant="primary"
    )

    new_quote_button.click(
        fn=get_quote,
        outputs=[quote_output, author_output]
    )

    app.load(
        fn=get_quote,
        outputs=[quote_output, author_output]
    )

if __name__ == "__main__":
    app.launch(share=True)
