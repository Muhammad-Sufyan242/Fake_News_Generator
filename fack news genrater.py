import random
subjects = [
    "Raja Qamar",
    "Missy Poppins",
    "Professor Mango",
    "Mayor Bumblebee",
    "Agent Pickle",
    "Ninja Aunty",
    "Captain Sofa",
    "Doctor Pancake",
    "Chef Rocket",
    "Librarian Thunder",
    "Sultan Biscuit",
    "Inspector Noodle",
    "The Ghost Mayor",
    "Detective Chai",
    "Teacher Stardust",
    "Farmer Glitter",
    "Traveler Zubi",
    "Mayor Cupcake",
    "Engineer Pixel",
    "Poet Lightning"
]

actions = [
    "declares war on soggy toast",
    "teaches cats to pay rent",
    "claims to time-travel with chai",
    "joins a circus to escape paperwork",
    "is caught dancing in parliament",
    "opens an overnight ghost-bakery",
    "rides to work on a unicycle",
    "prescribes laughter for headaches",
    "creates a curry that sings",
    "hosts a silent disco in the library",
    "announces free nap-time Thursdays",
    "follows a map to hidden socks",
    "replaces exams with treasure hunts",
    "grows balloons instead of pumpkins",
    "meets a talking mango abroad",
    "orders roads repainted in rainbow stripes",
    "builds a bridge made of pillows",
    "recites poems that make plants grow"
]

objects = [
    "and the whole city gasps!",
    "— witnesses can’t believe it.",
    "while neighbours cheer.",
    "and social media goes crazy.",
    "— cameras capture everything.",
    "and the nation laughs.",
    "as commuters stop for selfies.",
    "and restaurants are confused.",
    "while children try to join in.",
    "and gardeners are astonished.",
    "— tourists flock immediately.",
    "and even the mayor applauds.",
]
while True:
    print("\n📰 Welcome to the Funny Fake News Generator 📰")
    print("Type 'exit' anytime to quit.\n")
    
    subject = random.choice(subjects)
    action = random.choice(actions)
    obj = random.choice(objects)
    
    fake_news = f"{subject} {action} {obj}"
    print(fake_news)
    
    user_input = input("\nDo you want to generate more fake news? (yes/no): ").lower()
    
    if user_input in ["no", "exit"]:
        print("\nThanks for using our service! 😊")
        break