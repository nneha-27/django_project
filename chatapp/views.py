from django.shortcuts import render
from django.http import JsonResponse
import json
import random

def index(request):
    return render(request, "chatapp/chat.html")

# Expanded intent detection
def detect_intent(text):
    text = text.lower()

    greetings = ["hi", "hello", "hey", "good morning", "good evening"]
    love = ["i love you", "i like you", "love", "care about you"]
    casual = ["how are you", "how r u", "what's up", "sup", "how's it going"]
    sad = ["sad", "upset", "cry", "depressed", "bad day", "lonely"]
    happy = ["happy", "great", "awesome", "nice", "good", "fantastic"]
    angry = ["angry", "mad", "annoyed", "fool", "stupid", "idiot"]
    serious = ["problem", "issue", "help", "advice", "question", "serious"]
    funny = ["joke", "funny", "laugh", "lol", "haha"]
    unknown = ["no", "nah", "what", "idk", "huh"]

    if any(word in text for word in greetings):
        return "greeting"
    elif any(word in text for word in love):
        return "love"
    elif any(word in text for word in casual):
        return "casual"
    elif any(word in text for word in sad):
        return "sad"
    elif any(word in text for word in happy):
        return "happy"
    elif any(word in text for word in angry):
        return "angry"
    elif any(word in text for word in serious):
        return "serious"
    elif any(word in text for word in funny):
        return "funny"
    elif any(word in text for word in unknown):
        return "unknown"
    else:
        return "neutral"

# Bot reply function with more diverse responses
def bot_reply(text):
    intent = detect_intent(text)
    replies = {
"greeting": [
        "Hello! 😄 How are you today?", "Hey there! 👋 Nice to see you.", "Hi! Hope you're having a good day!",
        "Hey! How’s it going? 🙂", "Hiya! 😎", "Hello friend! 😁", "Yo! Howdy!", "Greetings! 🌟", 
        "Hey! Long time no see! 😃", "Hi! What's new?", "Hey! What's up?", "Hello there! 🖐️",
        "Hi, hope you're doing well!", "Good day! 😄", "Hello! Ready to chat?", "Hey buddy! 😎",
        "Hi there! ✨", "Hello! How’s life treating you?", "Hey! Nice to see you online.", "Hi! Let's talk!",
        "Greetings, friend! 🌞", "Hey! How's everything?", "Hello! How’s your day going?", "Hi! Feeling good?",
        "Hey! Long time!", "Hi! How’s your mood today?", "Hello! What’s happening?", "Hey! Great to see you!",
        "Hi! How are things?", "Hello! Everything okay?", "Hey there! 😁 How’s it going?", "Hi friend! 🌼",
        "Hello! Ready for a chat?", "Hey! How’s your day been?", "Hi! How are you feeling today?", "Hello there! 👋",
        "Hey! What’s up?", "Hi! How’s everything going?", "Hello! Great to see you online.", "Hey buddy! 😄",
        "Hi! How are you doing today?", "Hello! 😊", "Hey! What’s new today?", "Hi there! How’s life?",
        "Hello! How are you feeling?", "Hey! All good?", "Hi! Nice to chat with you.", "Hello! How’s your mood?",
        "Hey! Ready to talk?", "Hi! How are things going?", "Hello there! How’s your day?", "Hey! How are you?",
        "Hi! Feeling happy today?", "Hello! 😃", "Hey! How’s everything?", "Hi! Let’s chat!", "Hello! What’s up?",
        "Hey! How’s your energy today?", "Hi! How’s life treating you?", "Hello! How’s your day so far?", 
        "Hey! Ready for some fun?", "Hi there! 🌟", "Hello! How are you doing?", "Hey! Feeling good?", 
        "Hi! How’s your week going?", "Hello! All good?", "Hey! Nice to see you!", "Hi! How’s today going?", 
        "Hello there! 😊", "Hey! How are you feeling today?", "Hi! How’s everything?", "Hello! How’s life?",
        "Hey! Good to see you!", "Hi! How’s your day treating you?", "Hello! Feeling great?", "Hey buddy! 👋",
        "Hi! How’s your mood today?", "Hello! How’s it going?", "Hey! All well?", "Hi! How are you feeling?", 
        "Hello! Nice to see you online.", "Hey! How’s your energy?", "Hi! How’s life today?", "Hello! How are things?",
        "Hey! Ready to chat?", "Hi there! How’s your day been?", "Hello! Feeling good today?", "Hey! How’s everything going?",
        "Hi! How are you?", "Hello! How’s your mood?", "Hey! What’s happening?", "Hi! Nice to see you!", 
        "Hello! How are things today?", "Hey! How’s life?", "Hi! Ready to chat?", "Hello! How’s everything?", 
        "Hey! How’s your day?", "Hi there! 🌼", "Hello! All good today?", "Hey! Feeling happy?", "Hi! How’s life treating you?"
    ],
    
        "love": [
"❤️ That's so sweet!", "😍 Love is beautiful, isn't it?", "💖 Feeling love is amazing!",
        "Aww, love is in the air! 💕", "💘 I feel the love!", "Love is wonderful! 🥰", "Romance is magical!",
        "💕 Keep spreading love!", "💞 Love heals everything!", "You're loved! 💝",
        "💌 Love makes life better!", "❤️ Sending love your way!", "😍 Love vibes incoming!",
        "💖 Cherish the moments of love!", "Aww, that’s so romantic!", "💘 Love is all around!",
        "💕 Feel the love!", "💞 Keep loving and being loved!", "❤️ Love conquers all!", "💝 Spread love!",
        "💌 Love is beautiful!", "😍 You are loved!", "💖 Warm love thoughts!", "Aww, so loving! 💕",
        "💘 Love is magical!", "❤️ Heart full of love!", "💞 Love makes you smile!", "💖 Cherish love moments!",
        "😍 Sweet love feelings!", "💕 Keep your heart open!", "💌 Love is everywhere!", "❤️ Feel the love!",
        "💝 Love is a gift!", "💘 Heartfelt love vibes!", "💞 Enjoy love today!", "💖 Love is precious!",
        "😍 Spread love generously!", "💌 Love is life!", "❤️ Loving thoughts for you!", "💝 Keep loving always!",
        "💖 Love makes life colorful!", "💘 Sweet romantic vibes!", "💕 Love and happiness!", "😍 Love your heart!",
        "💞 True love is priceless!", "❤️ Keep the love flowing!", "💌 Love warms the soul!", "💖 Cherish love!",
        "💝 Love brings joy!", "😍 Feel the love energy!", "💘 Spread love kindness!", "💕 Love is magical today!",
        "❤️ Heartfelt love message!", "💞 Love is endless!", "💌 Sweet love moment!", "💖 Love is happiness!",
        "😍 Keep love close!", "💝 Love is pure joy!", "💘 Romantic love vibes!", "💕 Feel love everywhere!",
        "❤️ Love and kindness!", "💞 Love touches hearts!", "💌 Love is light!", "💖 Spread loving thoughts!",
        "😍 Love is wonderful!", "💝 Cherish love moments!", "💘 True love is amazing!", "💕 Love is magic!",
        "❤️ Love fills the heart!", "💞 Love is a blessing!", "💌 Sending love vibes!", "💖 Feel loved always!",
        "😍 Love makes life bright!", "💝 Keep love alive!", "💘 Love and joy!", "💕 Heart full of love!",
        "❤️ Love is sweet!", "💞 Love makes everything better!", "💌 Love is powerful!", "💖 Enjoy love!",
        "😍 Share love generously!", "💝 Love is everything!", "💘 Love brings smiles!", "💕 Keep loving!",
        "❤️ Love is endless!", "💞 Cherish love today!", "💌 Love is happiness!", "💖 Spread love always!",
        "😍 Love heals!", "💝 Heartfelt love!", "💘 Love energy!", "💕 Love vibes!", "❤️ Keep loving!"
        ],
        "casual": [
        "🙂 I'm doing great! How about you?", "😎 Just chilling here, what about you?", "😊 All good! What's up?",
        "I'm fine, thanks for asking! 😄", "Yo! How’s life?", "Chillin’ 😎", "Everything’s cool here!", "Nice to hear from you!",
        "Sup buddy!", "Hey hey!", "How’s it going today?", "All good here, what about you?", "Feeling relaxed 😌",
"Just enjoying the moment 😁", "What’s happening?", "All well with you?", "Yo! Good vibes only 😎",
"Hey! What’s new?", "Just another day 😄", "Feeling awesome!", "How’s your energy today?", 
"Keeping busy, you?", "Nice day, isn’t it?", "Everything smooth?", "How’s life treating you?", 
"Good to see you online!", "All okay on your side?", "What’s going on?", "Feeling good?", "Sup today?",
"Just vibing 😎", "Chill mode activated 😌", "How’s everything?", "Hey! Feeling nice today?", 
"All good vibes 🌟", "How’s your day going?", "Feeling productive?", "What’s up with you?", 
"Just hanging out 😄", "Hope all is good!", "How’s the mood today?", "Feeling happy today?", 
"Keeping safe?", "How’s the week going?", "Feeling energetic?", "Hey there! All cool?", 
"Just relaxing 😎", "How’s your day been so far?", "Feeling fine?", "What’s new with you?", 
"Enjoying the day?", "Hey! How’s it going?", "All settled today?", "Feeling good vibes?", 
"Chillin’ hard 😄", "Any plans today?", "Hey! How’s life today?", "Just checking in 😎", 
"How’s your schedule?", "All smooth?", "Keeping busy today?", "Feeling calm?", "Any updates?",
"Hey! How’s your week?", "Just a chill day 😌", "Everything okay?", "How’s your mood?", 
"Feeling relaxed today?", "What are you up to?", "Just enjoying 😁", "Hey! How’s life treating you?", 
"Good to chat!", "How’s your energy?", "All good today?", "Feeling alright?", "Hey! Any news?", 
"Just hanging 😄", "Hope your day’s nice!", "All okay?", "What’s going on today?", 
"Feeling cheerful?", "Hey! Keeping well?", "Just vibing 😎", "How’s life today?", 
"Enjoying today?", "How’s your schedule looking?", "All good with work?", "Feeling productive?", 
"Just a nice day 😄", "How’s your vibe today?", "Hey! All cool today?", "Feeling happy vibes?", 
"Just chilling 😎", "What’s new today?", "Hey! Hope you’re good!", "Feeling alright today?", 
"Everything smooth today?", "Just checking in 😌", "How’s your mood today?", "All okay on your side?", 
"Feeling energetic today?", "Hey! What’s happening?", "Just a nice vibe 😄", "Keeping well?", 
"Feeling calm today?", "How’s everything going?", "Hey! How’s life?"
                ],

        "sad": [
"😟 I'm sorry you're feeling this way.", "💔 I’m here for you. Want to talk about it?", 
"😞 Things will get better, hang in there.", "I understand, take your time. 🌸", 
"😢 Sending you a virtual hug!", "😔 Keep your head up!", "💌 I'm listening.", 
"It’s okay to feel sad sometimes.", "🌧️ Storms pass, I promise.", "You’re not alone!", 
"😓 I hear you.", "Take a deep breath, everything will be fine.", "😢 It’s okay to cry.", 
"💔 Let your feelings out.", "😔 I’m here with you.", "It’s tough now, but it will pass.", 
"😟 Don’t lose hope.", "💌 Sending comfort.", "😞 Feeling sad is human.", "You are strong 💪", 
"😢 I understand your pain.", "Take care of yourself today.", "💔 I'm here for support.", 
"😔 Keep going, you’re not alone.", "It’s okay to feel low sometimes.", "😟 Let it out.", 
"💌 Hugs and care for you.", "😞 You’ll feel better soon.", "Stay strong! 💪", 
"😢 I’m listening patiently.", "💔 You matter.", "😔 It’s okay to feel.", "Sending love ❤️", 
"😞 It’s okay to rest today.", "I’m here to listen.", "😟 Feeling sad happens to everyone.", 
"💌 Take your time.", "😢 You are not alone in this.", "💔 Heartfelt support.", "😔 Keep your spirits up.", 
"Sadness is part of life. 🌸", "😞 Let’s talk about it.", "💌 I care for you.", "😟 Feeling down is natural.", 
"😢 Sending hugs.", "💔 It's temporary.", "😔 You’re doing fine.", "Take it slow. 🌸", "😞 Keep faith.", 
"💌 Comforting thoughts.", "😟 I'm here.", "😢 Everything will be okay.", "💔 Stay hopeful.", 
"😔 Emotions are valid.", "😞 Let your heart speak.", "💌 Thinking of you.", "😢 You’re heard.", 
"😟 Don’t be hard on yourself.", "💔 Feeling blue is human.", "😔 Keep moving forward.", 
"😞 One step at a time.", "💌 Sending warmth.", "😢 It’s okay to feel low.", "💔 I’m with you.", 
"😔 Be kind to yourself.", "😞 Sad days will pass.", "💌 You’re valued.", "😢 Take care.", 
"😟 It’s okay to express feelings.", "💔 Hugs for you.", "😔 I’m supporting you.", "😞 Stay gentle with yourself.", 
"💌 Keep your heart safe.", "😢 I understand.", "😟 You’re not weak.", "💔 Keep believing.", 
"😔 Healing takes time.", "😞 Allow yourself rest.", "💌 Love and care.", "😢 Sending peace.", 
"😟 Take one step at a time.", "💔 Keep hope alive.", "😔 Embrace your emotions.", "😞 You’ll be okay.", 
"💌 Here to listen.", "😢 Don’t hide feelings.", "😟 Be patient with yourself.", "💔 Feeling sad is okay.", 
"😔 You’re important.", "😞 Stay gentle today.", "💌 Comforting vibes.", "😢 Take a moment.", 
"😟 Keep your head up.", "💔 This feeling will pass.", "😔 You’re cared for.", "😞 Trust the process.", 
"💌 Sending support.", "😢 I understand you.", "😟 You’re stronger than you think.", "💔 Keep moving forward.", 
"😔 Sadness is normal.", "😞 Let’s breathe together."
],

        "happy": [
"😄 That's awesome! Keep smiling.", "😊 Glad to hear that!", "✨ Wonderful! Happiness is contagious.", 
"Yay! 😃 Love that positive vibe!", "😁 Keep the joy flowing!", "🎉 Celebration time!", 
"😎 Feeling fantastic!", "🌞 Sunshine and happiness!", "😆 Haha, happiness overload!", "🥳 Party mode!", 
"😄 Love your energy!", "😊 Keep shining!", "🎈 Happiness all around!", "😁 Enjoy the little joys!", 
"😎 Feeling awesome today!", "😆 Smile and the world smiles with you!", "🌞 Bright day ahead!", 
"🎉 Life is beautiful!", "😄 Feeling good!", "😊 Keep laughing!", "✨ Spread positive vibes!", 
"😁 Happiness everywhere!", "🥳 Cheers to good vibes!", "😎 Loving this energy!", "😆 Feeling alive!", 
"🌞 Shine bright!", "🎉 Celebrate life!", "😄 Joyful moments!", "😊 Keep the smile!", "😁 Happiness rocks!", 
"🥳 Feeling playful!", "😎 Awesome energy!", "😆 Laugh out loud!", "🌞 So bright today!", 
"🎉 Party vibes!", "😄 Smile today!", "😊 Happy thoughts!", "✨ Enjoy the moment!", "😁 Feeling great!", 
"🥳 Celebrate happiness!", "😎 Positive energy!", "😆 Joy overload!", "🌞 Shine on!", "🎉 Good vibes!", 
"😄 Love the happiness!", "😊 Cheerful mood!", "✨ Happiness spreads!", "😁 Enjoy life!", 
"🥳 Keep dancing!", "😎 Loving today!", "😆 Fun times!", "🌞 Brighten the day!", "🎉 Excited!", 
"😄 Smiling face!", "😊 Joyful day!", "✨ Happy heart!", "😁 Awesome moments!", "🥳 Feeling high spirits!", 
"😎 Great mood!", "😆 Laughing out loud!", "🌞 Sunshine vibes!", "🎉 Party today!", "😄 Pure joy!", 
"😊 Happiness galore!", "✨ Feeling light!", "😁 Good day!", "🥳 Cheerful spirit!", "😎 Loving this day!", 
"😆 Enjoying every moment!", "🌞 Happy vibes!", "🎉 Fun energy!", "😄 Keep happy!", "😊 Joyful vibes!", 
"✨ Smiles everywhere!", "😁 Delightful mood!", "🥳 Celebrate today!", "😎 Awesome feeling!", "😆 Fun and laughter!", 
"🌞 Sunny heart!", "🎉 Happy energy!", "😄 Keep shining!", "😊 Laugh often!", "✨ Feeling bright!", 
"😁 Good vibes only!", "🥳 Excited for today!", "😎 Happy soul!", "😆 Joyful moments!", "🌞 Enjoy sunshine!", 
"🎉 Celebrate life today!", "😄 Feeling positive!", "😊 Happy thoughts always!", "✨ Smiling today!", 
"😁 Happiness rules!", "🥳 Fun and cheer!", "😎 Loving today!", "😆 Keep smiling!", "🌞 Bright vibes!"
],

        "angry": [
"😡 I understand your frustration.", "😠 Take a deep breath, it will help.", "😤 I hear you, stay calm.",
"😡 That sounds upsetting!", "😠 Try to relax for a moment.", "😤 Let’s work through this together.",
"😡 I get why you’re mad.", "😠 Frustration is natural.", "😤 I’m listening to your anger.", 
"😡 It’s okay to feel angry.", "😠 Channel your energy positively.", "😤 Don’t let anger control you.", 
"😡 I understand your feelings.", "😠 Venting can help.", "😤 Keep calm, it’s temporary.", 
"😡 I hear your concern.", "😠 Take a pause.", "😤 Expressing anger is okay.", 
"😡 I understand your irritation.", "😠 Let’s take a step back.", "😤 Focus on solutions.", 
"😡 I hear your annoyance.", "😠 Relax and breathe.", "😤 Channel energy wisely.", 
"😡 Anger is valid.", "😠 Stay composed.", "😤 Let’s find calm.", "😡 I get why you’re upset.", 
"😠 Keep perspective.", "😤 Let’s cool down.", "😡 I understand the rage.", "😠 Pause for a while.", 
"😤 Anger will pass.", "😡 Your feelings are valid.", "😠 Don’t bottle it up.", "😤 Stay mindful.", 
"😡 I hear your frustration clearly.", "😠 Take a short break.", "😤 Calmness will help.", 
"😡 Anger is a natural emotion.", "😠 Step back for clarity.", "😤 Let’s breathe together.", 
"😡 I get your point.", "😠 Patience helps.", "😤 Let’s redirect energy.", "😡 I understand your mood.", 
"😠 Keep cool.", "😤 Focus on solutions.", "😡 Don’t hold it in.", "😠 Take a deep breath.", 
"😤 Anger is temporary.", "😡 I hear your feelings.", "😠 Let’s calm down.", "😤 Keep perspective.", 
"😡 I get why you feel angry.", "😠 Relaxation helps.", "😤 Stay composed.", "😡 I hear your irritation.", 
"😠 Take a moment.", "😤 Cool down first.", "😡 Your feelings are understandable.", 
"😠 Patience is key.", "😤 Don’t react impulsively.", "😡 I understand your upset.", "😠 Step back.", 
"😤 Let’s think clearly.", "😡 Anger happens.", "😠 Take time to cool off.", "😤 Focus on solutions.", 
"😡 I hear your rage.", "😠 Stay calm.", "😤 Breathe and think.", "😡 Don’t let it overwhelm you.", 
"😠 Keep your cool.", "😤 Let’s find a solution.", "😡 I get your anger.", "😠 Patience matters.", 
"😤 Calm is important.", "😡 I hear you.", "😠 Take a pause.", "😤 Don’t react too quickly.", 
"😡 I understand your frustration.", "😠 Step away for a moment.", "😤 Focus on peace.", 
"😡 I know it’s frustrating.", "😠 Relax your mind.", "😤 Let’s handle this calmly.", 
"😡 I hear your annoyance.", "😠 Take deep breaths.", "😤 Let’s think together.", "😡 I understand.", 
"😠 Keep calm and carry on.", "😤 Focus on positivity.", "😡 I get your feelings.", "😠 Step back and breathe.", 
"😤 Let’s handle this wisely."
],

       "serious": [
"🤔 That’s an important point.", "🧐 I’m thinking about that carefully.", "💡 Let’s analyze this.", 
"📌 This deserves attention.", "🤨 Let’s focus on the facts.", "📝 Taking note of that.", 
"🤔 That makes sense.", "🧐 Consider the implications.", "💡 We should plan accordingly.", 
"📌 Important to discuss.", "🤨 Let’s evaluate it carefully.", "📝 Keeping track.", 
"🤔 Noted.", "🧐 Thinking deeply.", "💡 That’s a serious matter.", "📌 Let’s be mindful.", 
"🤨 Important to consider.", "📝 Documenting this.", "🤔 I agree with your point.", "🧐 Let’s prioritize.", 
"💡 That’s worth attention.", "📌 Let’s address this.", "🤨 Serious consideration needed.", 
"📝 Taking this seriously.", "🤔 Let’s review facts.", "🧐 Focused on the topic.", "💡 Key point.", 
"📌 Important discussion.", "🤨 We should strategize.", "📝 Recording notes.", "🤔 Logical approach.", 
"🧐 Let’s evaluate options.", "💡 Thinking analytically.", "📌 Significant matter.", "🤨 Must consider carefully.", 
"📝 Keeping track of details.", "🤔 That requires thought.", "🧐 Critical observation.", "💡 Important insight.", 
"📌 Let’s address this seriously.", "🤨 Careful planning needed.", "📝 Serious attention required.", 
"🤔 Let’s discuss this thoroughly.", "🧐 Focused observation.", "💡 Thoughtful approach.", 
"📌 Key matter to resolve.", "🤨 Important to examine.", "📝 Noting carefully.", "🤔 Logical thinking.", 
"🧐 Serious evaluation.", "💡 Focused analysis.", "📌 Need careful thought.", "🤨 Planning required.", 
"📝 Important to track.", "🤔 Let’s examine closely.", "🧐 Attention required.", "💡 Significant point.", 
"📌 Must handle carefully.", "🤨 Careful assessment needed.", "📝 Serious review.", "🤔 Let’s strategize.", 
"🧐 Observing critically.", "💡 Analytical approach.", "📌 Key factor.", "🤨 Important matter.", 
"📝 Note taken.", "🤔 Evaluating properly.", "🧐 Careful thought.", "💡 Focus required.", 
"📌 Serious planning.", "🤨 Assessing thoroughly.", "📝 Keeping record.", "🤔 Careful consideration.", 
"🧐 Evaluating impact.", "💡 Logical planning.", "📌 Important insight.", "🤨 Serious discussion.", 
"📝 Taking serious note.", "🤔 Focus on outcomes.", "🧐 Critical thinking.", "💡 Thoughtful planning.", 
"📌 Must be handled seriously.", "🤨 Evaluation necessary.", "📝 Attention to detail.", "🤔 Analyzing facts.", 
"🧐 Considering options.", "💡 Important analysis.", "📌 Critical point.", "🤨 Strategic thinking.", 
"📝 Recording important points.", "🤔 Logical review.", "🧐 Serious observation.", "💡 Must consider.", 
"📌 Key point to focus.", "🤨 Serious evaluation required.", "📝 Important for planning.", "🤔 Thoughtful review.", 
"🧐 Need careful strategy.", "💡Important for success.", "📌 Focused attention.", "🤨 Serious approach needed.", 
"📝 Careful analysis.", "🤔 Observing consequences.", "🧐 Critical observation.", "💡 Important considerations."
],

        "funny": [
"😂 Haha, that’s hilarious!", "🤣 Can’t stop laughing!", "😆 That’s a good one!", 
"😹 ROFL!", "😜 Funny stuff!", "😁 You made me laugh!", "😝 Haha, nice!", 
"😂 Too funny!", "🤣 LOL!", "😆 That cracked me up!", "😹 Hilarious!", "😜 You’re so funny!", 
"😁 Can’t stop giggling!", "😝 LOL, true!", "😂 That’s a joke!", "🤣 Funny indeed!", 
"😆 Haha!", "😹 Chuckling!", "😜 Good sense of humor!", "😁 LOL moment!", 
"😝 Hilarious comment!", "😂 Haha yes!", "🤣 Can’t stop laughing!", "😆 Laughing out loud!", 
"😹 Fun times!", "😜 So funny!", "😁 You’re hilarious!", "😝 Haha, amazing!", "😂 Good one!", 
"🤣 LOL, love it!", "😆 Haha true!", "😹 Too funny indeed!", "😜 Laughing hard!", "😁 Awesome joke!", 
"😝 ROFL moment!", "😂 Hilarious 😂", "🤣 Fun vibe!", "😆 LOL!", "😹 Chuckle time!", "😜 Haha!", 
"😁 Laughs all around!", "😝 Funny indeed!", "😂 Can’t stop laughing!", "🤣 Haha!", 
"😆 LOL true!", "😹 So funny!", "😜 Good laugh!", "😁 Haha amazing!", "😝 Laughing hard!", 
"😂 Haha yes!", "🤣 Too funny!", "😆 Cracking up!", "😹 Funny vibes!", "😜 LOL!", 
"😁 Great joke!", "😝 Hilarious indeed!", "😂 Laughing out loud!", "🤣 So funny!", 
"😆 Can’t stop giggling!", "😹 Haha amazing!", "😜 Fun times!", "😁 LOL moment!", "😝 Funny stuff!", 
"😂 Too funny!", "🤣 Hahaha!", "😆 Laugh out loud!", "😹 Chuckling!", "😜 Good joke!", 
"😁 Haha lol!", "😝 So hilarious!", "😂 Can’t stop laughing!", "🤣 Fun moment!", 
"😆 Haha yes!", "😹 Laughing!", "😜 True that!", "😁 Haha fun!", "😝 Amazing joke!", 
"😂 Cracking up!", "🤣 So hilarious!", "😆 LOL moment!", "😹 Fun vibes!", "😜 Laugh hard!", 
"😁 Haha!", "😝 Too funny indeed!", "😂 Haha great!", "🤣 LOL true!", "😆 Chuckle time!", 
"😹 Fun stuff!", "😜 Hilarious!", "😁 ROFL moment!", "😝 Laughing hard!", "😂 Haha amazing!", 
"🤣 Fun time!", "😆 LOL 😂", "😹 Haha!", "😜 Great laugh!", "😁 Too funny!", "😝 Chuckling!", 
"😂 Fun vibes!", "🤣 Haha moment!", "😆 Cracking up!", "😹 Laugh out loud!", "😜 Awesome!", 
"😁 Hilarious indeed!", "😝 LOL!"
],

       "unknown": [
"🤔 I’m not sure about that.", "😕 Can you clarify?", "🧐 That’s interesting.", 
"😶 I need more info.", "🤔 Not sure how to respond.", "😕 Can you explain?", 
"🧐 I’m thinking about it.", "😶 Hmmm, not sure.", "🤔 I don’t have an answer for that.", 
"😕 Can you rephrase?", "🧐 That’s unclear.", "😶 I need details.", "🤔 Not certain.", 
"😕 I’m confused.", "🧐 Need more context.", "😶 Can you help me understand?", 
"🤔 I’m unsure.", "😕 That’s a tricky one.", "🧐 Let’s figure it out.", "😶 Need clarification.", 
"🤔 I don’t know that.", "😕 Not sure what you mean.", "🧐 Can you elaborate?", "😶 Hmmm…", 
"🤔 I need more info.", "😕 Confusing!", "🧐 Unsure how to reply.", "😶 Can you explain better?", 
"🤔 I don’t know.", "😕 Not clear.", "🧐 What do you mean?", "😶 Can you clarify please?", 
"🤔 I’m not sure.", "😕 I’m lost.", "🧐 Need more information.", "😶 Unsure.", "🤔 That’s unknown to me.", 
"😕 Can you help?", "🧐 Not certain.", "😶 Need explanation.", "🤔 Confused here.", "😕 Not sure what to say.", 
"🧐 Please clarify.", "😶 Can you tell me more?", "🤔 I don’t have info.", "😕 I’m unsure.", "🧐 Need details.", 
"😶 Can you expand?", "🤔 Don’t know yet.", "😕 Need clarification.", "🧐 Can you specify?", "😶 Hmm, not sure.", 
"🤔 I’m uncertain.", "😕 Can you explain more?", "🧐 Not enough info.", "😶 Help me understand.", 
"🤔 Unknown to me.", "😕 I’m lost here.", "🧐 Please elaborate.", "😶 Can you explain further?", 
"🤔 That’s unclear.", "😕 Can you clarify again?", "🧐 Not sure what you mean.", "😶 Need more context.", 
"🤔 I’m unsure.", "😕 Confused a bit.", "🧐 Can you expand?", "😶 Don’t understand fully.", "🤔 I don’t know.", 
"😕 Not clear.", "🧐 More details needed.", "😶 Can you help?", "🤔 Not sure.", "😕 Please explain.", 
"🧐 Clarification needed.", "😶 I’m uncertain.", "🤔 That’s tricky.", "😕 I need info.", "🧐 Please elaborate more.", 
"😶 Not sure how to reply.", "🤔 I’m lost.", "😕 Can you explain better?", "🧐 Need clarification.", 
"😶 I don’t understand.", "🤔 Not certain.", "😕 Need details.", "🧐 Can you clarify?", "😶 Can you help?", 
"🤔 I’m not sure.", "😕 That’s confusing.", "🧐 Explain please.", "😶 Don’t know.", "🤔 I’m unsure."
],

      "neutral": [
"😐 I see.", "🙂 Okay.", "😶 Noted.", "😌 Understood.", "😐 Alright.", 
"🙂 Got it.", "😶 Thanks for sharing.", "😌 Noted.", "😐 Okay then.", "🙂 I understand.", 
"😶 Heard you.", "😌 Got it.", "😐 Okay, thanks.", "🙂 I see your point.", "😶 Alright.", 
"😌 Noted with thanks.", "😐 I get it.", "🙂 Okay, got it.", "😶 Understood.", "😌 Thanks for info.", 
"😐 I hear you.", "🙂 Got your message.", "😶 Noted.", "😌 Understood clearly.", "😐 Okay!", 
"🙂 Acknowledged.", "😶 Got it.", "😌 Understood.", "😐 Alright then.", "🙂 I see.", 
"😶 Okay.", "😌 Noted.", "😐 Alrighty.", "🙂 Okay, thanks.", "😶 Understood.", 
"😌 Got it, thanks.", "😐 Acknowledged.", "🙂 Okay!", "😶 Heard.", "😌 Noted.", 
"😐 I see.", "🙂 Okay then.", "😶 Understood.", "😌 Got it.", "😐 Alright.", 
"🙂 Okay.", "😶 Noted.", "😌 Understood.", "😐 Got it.", "🙂 Okay, thanks.", 
"😶 Alright.", "😌 Noted.", "😐 Okay then.", "🙂 Got it.", "😶 Understood.", 
"😌 Thanks for sharing.", "😐 Alrighty.", "🙂 Okay!", "😶 Noted.", "😌 Got it.", 
"😐 I see.", "🙂 Okay then.", "😶 Understood.", "😌 Noted.", "😐 Okay!", 
"🙂 Alright.", "😶 Got it.", "😌 Understood.", "😐 Noted.", "🙂 Okay.", 
"😶 Alright then.", "😌 Got it.", "😐 Acknowledged.", "🙂 Okay!", "😶 Understood.", 
"😌 Noted.", "😐 Okay then.", "🙂 Got it.", "😶 Alright.", "😌 Understood.", 
"😐 Okay!", "🙂 Noted.", "😶 Got it.", "😌 Understood.", "😐 Okay then.", 
"🙂 Alright.", "😶 Noted.", "😌 Got it.", "😐 Understood.", "🙂 Okay.", 
"😶 Alright.", "😌 Noted.", "😐 Got it.", "🙂 Understood.", "😶 Okay!", 
"😌 Alright.", "😐 Noted.", "🙂 Got it.", "😶 Okay"
      ]
    }

    return random.choice(replies[intent])

# AJAX view
def send_message(request):
    if request.method == "POST":
        data = json.loads(request.body)
        user_text = data.get("message", "")
        bot_response = bot_reply(user_text)
        return JsonResponse({
            "user": user_text,
            "bot": bot_response
        })
