#Breach Bot Starter Code
breachYear = 2019

#Greets user
print("Hello! I'm Breach Bot.")
userName = input("What is your name?\n")
print("Nice to meet you " + userName)

#Recounts start of breach
todaysYear = input("What year is it?\n")
timePassed = int(todaysYear) - breachYear
print("Wow! That means it has been " + str(timePassed) + " years since 2019!")

#Introduces breach
print("Would you like to learn about the Facebook data breach in 2019?")
giveInfo = input("Type 'yes' or 'no'\n")

#Explains breach
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) breach details, (b) organization's response, or (c) I would like to hear your reflection")
  topic = input()
  
  if topic.lower() == "a":
    print("Personal information of 533 million Facebook users across 106 countries was scraped from user profiles on the platform, including phone numbers, full names, locations, some email addresses, and other details. Facebook stated that 'malicious actors' had scraped the data by exploiting a vulnerability in a now-defunct feature on the platform that allowed users to find each other by phone number.")
  
  elif topic.lower() == "b":
    print("After the data breach, Facebook found and fixed the issue in August 2019 and said they were “confident” the same route the hackers took can no longer be used to scrape personal data. Facebook decided whether or not to notify its users, and concluded that it wasn’t an issue users could solve on their own.")
  
  elif topic.lower() == "c":
      print()
  
  else:
    print("Sorry, I didn't catch that. Choose one of the options listed.")
  
  input("Press enter to continue\n")

#------

#Introduces my take
print("\nI'm excited to share my perspective with you. Are you ready to hear my take?")
giveInfo = input("Type 'yes' or 'no'\n")

#Shares my take
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) relation to CIA Triad, (b) my reaction, (c) my advice, (d) none")
  topic = input()
  
  if topic.lower() == "a":
    print("This data breach connects to confidentiality because Facebook users' private information was scraped by malicious actors, meaning that their personal data was not kept confidential.")
  
  elif topic.lower() == "b":
    print("I disagree with the organization's response because users should have been notified that their personal information was compromised and exposed. They deserved to know so they could take necessary action to protect their personal information.")
  
  elif topic.lower() == "c":
      print("I would convince victims to take action by explaining the risks of having their personal information exposed.")
      print()
      print("My advice would be to be cautious of suspicious messages and scams, and to protect their accounts with strong passwords, a mix of uppercase and lowercase letters, special characters, and at least 16 characters long, and two factor authentication.")

  elif topic.lower() == "d":
      break

  else:
    print("Sorry, I didn't catch that. Choose one of the options listed.")
  
  input("Press enter to continue\n")

#Chatbot ends conversation
print("Thanks for chatting with me, and I hope you learned something new!")
