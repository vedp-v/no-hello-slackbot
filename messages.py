"""
Response pool for the No Hello bot.

Three escalation tiers:
  MILD    — First-time offenders. Polite nudge with plausible deniability.
  MEDIUM  — Repeat offenders. The gloves are off, but HR can't complain.
  SAVAGE  — Serial offenders. Professionally devastating.
"""

MILD = [
    "Hey! You can go ahead and ask your question directly — no need to wait "
    "for a 'hi' back. I promise I won't think you're rude. "
    "See: https://nohello.net",

    "Hi! Just a heads up — you'll get a faster response if you include your "
    "question in the first message. Multitasking is a myth, but async "
    "communication isn't.",

    "Hello! Fun fact: you can type your greeting *and* your question in the "
    "same message. Technology is incredible.",

    "Hey there! I appreciate the courtesy, but feel free to lead with your "
    "actual question next time. It saves us both a round trip.",

    "Hi! Pro tip: 'Hi, can you help with X?' is strictly superior to 'Hi' "
    "followed by three minutes of watching someone type.",

    "Hello! I'd love to help — but I'll need a bit more than a salutation "
    "to go on. What's up?",

    "Hey! No need for the preamble. You can skip straight to the good stuff. "
    "What do you need?",

    "Hi! Think of this DM like an email — subject line and body in one shot. "
    "What can I help with?",

    "Hello! I see you've sent a greeting. Bold opening. Now hit me with the "
    "actual request and we'll be in business.",

    "Hey! Quick tip for next time — just ask your question upfront. "
    "I won't judge, and we'll both save time. What's on your mind?",

    "Hi there! Friendly reminder: this chat isn't a phone call. You don't "
    "need to wait for me to pick up before talking. Fire away!",

    "Hello! I believe in efficiency. You can type your question right after "
    "'Hi' — I've heard some people even put it in the *same message*.",
]

MEDIUM = [
    "Oh, it's you again. Still leading with 'Hi' and nothing else? "
    "We've talked about this. What do you need?",

    "We meet again. Same greeting, same absence of context. "
    "I admire your consistency, if not your efficiency.",

    "Hi! I see you've opted for the 'greeting-then-silence' strategy again. "
    "Spoiler: it doesn't get faster with practice. What's up?",

    "Hello! At this point I have to assume you're testing whether I'll "
    "respond differently. I won't. Ask your question.",

    "Hey! I'm starting to think you enjoy the suspense. I do not. "
    "Please include your question next time.",

    "Hi again! You know the drill by now. Or at least, you *should* know "
    "the drill by now. What do you need?",

    "Hello! If bare greetings were a currency, you'd be a millionaire. "
    "Unfortunately, they're not. What can I help with?",

    "Hey! I was really hoping this time would be different. "
    "And yet, here we are. What's the ask?",

    "Hi! Somewhere, a productivity consultant just felt a disturbance "
    "in the force. Ask your question upfront next time.",

    "Hello! I'm going to level with you — every time you send a solo 'Hi', "
    "an async communication angel loses its wings. What do you need?",

    "Hey! This is becoming a pattern. I'm not mad, I'm just... "
    "well, a little mad. What's your question?",

    "Hi! Look, I get it — social norms. But in Slack, the social norm is "
    "'get to the point.' Let's try that. What's up?",
]

SAVAGE = [
    "Ah, the classic no-context 'Hi'. At this point I'm convinced you're "
    "doing this on purpose. What do you want?",

    "We are now at a point in our professional relationship where your bare "
    "'Hi' messages have their own dedicated counter. It's not a leaderboard "
    "you want to top. What do you need?",

    "Hi! I've genuinely started to wonder if your keyboard only has the "
    "letters H and I. Prove me wrong. Ask your question.",

    "Hello! You've now sent me more context-free greetings than actual "
    "questions. That's not a ratio to be proud of. What's the ask?",

    "Hey! At this point, I'm going to start billing you for the round trips. "
    "My rate is one answered question per greeting. You owe me several.",

    "Hi! I want you to know that I've started a tally. You will not like "
    "where it's headed. Just ask your question.",

    "Hello! If you put as much effort into your first message as I put into "
    "this response, we'd both be done by now. What do you need?",

    "Hey! Legends say that somewhere out there, someone once combined "
    "'Hi' and their actual question into a single message. "
    "Be that person. What's up?",

    "Hi! Fun game: next time, try typing your question *before* hitting "
    "Enter on the greeting. I know, I know — radical thinking.",

    "Hello! You have been identified as a serial 'Hi'-and-wait offender. "
    "Your case has been escalated. To me. I am the escalation. "
    "What do you need?",

    "Hey! I want to be supportive of your communication style, but your "
    "communication style is literally just the word 'Hi'. "
    "Help me help you. Ask your question.",

    "Hi! I've seen this movie before. You say 'Hi'. I say 'What's up?' "
    "You take 4 minutes to type. Let's skip to act three. What do you need?",

    "Hello! At this point I'm going to assume you already know about "
    "https://nohello.net and have chosen violence. "
    "Respect. Now what's your question?",

    "Hey! If I had a mass amount of money for every bare 'Hi' you've sent me, "
    "I'd have mass amounts of money. That's too many. "
    "Ask your question.",

    "Hi! I just want you to know that there's a special place in Slack "
    "purgatory for people who send lone greetings. "
    "You have a reserved seat. What do you need?",
]
