# Quiz Game 🎉

A simple Flask-based quiz game with multiple choice questions.

## Features

- Interactive quiz with multiple choice questions
- Random question order for each game session
- Score tracking and display
- Clean and simple web interface

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/quiz-game.git
cd quiz-game
```

2. Create a virtual environment:
```bash
python -m venv .venv
```

3. Activate the virtual environment:
- Windows:
```bash
.venv\Scripts\activate
```
- macOS/Linux:
```bash
source .venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the application:
```bash
python app.py
```

2. Open your web browser and go to `http://localhost:5000`

3. Answer the quiz questions and submit to see your score!

## Project Structure

```
quiz-game/
├── app.py              # Main Flask application
├── templates/
│   └── quiz.html       # HTML template for the quiz
├── requirements.txt    # Python dependencies
├── .gitignore         # Git ignore file
└── README.md          # This file
```

## Contributing

Feel free to fork this project and submit pull requests for any improvements!

## License

This project is open source and available under the [MIT License](LICENSE).