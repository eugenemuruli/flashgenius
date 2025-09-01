# FlashGenius – AI Study Buddy

**Built by: Eugene Muruli**  
A smart flashcard generator that turns study notes or voice input into interactive quizzes using AI.  
Aligned with **UN SDG 4: Quality Education**.

🎯 **Live Demo**: [https://flashgenius-eugenemuruli.bolt.new](https://flashgenius-eugenemuruli.bolt.new)  
📘 **Pitch Deck**: [View Here](https://docs.google.com/presentation/d/your-pitch-link/edit?usp=sharing)  
🎥 **Video Demo**: [Watch Here](https://youtu.be/your-video-id)

---

## 🚀 Features

- ✍️ Paste or **speak** your study notes (voice input supported)
- 🤖 AI generates **5 quiz questions & answers** using Hugging Face
- 🔁 Flip flashcards with smooth animations
- ☁️ Flashcards saved in **Supabase** database
- 💳 Monetization-ready with **IntaSend** (premium plan)

---

## 🛠️ Tech Stack

| Layer      | Technology                         |
| ---------- | ---------------------------------- |
| Frontend   | HTML, CSS, JavaScript              |
| Backend    | Python + Flask                     |
| AI         | Hugging Face Inference API (GPT-2) |
| Database   | Supabase (PostgreSQL)              |
| Deployment | Bolt.new                           |

---

## 🔐 Environment Variables

Create a `.env` file:

```env
HF_API_KEY=your_huggingface_token
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_ANON_KEY=your-anon-key
```
