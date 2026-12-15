spam_keyword={# Original assignment keywords
    "make a lot of money",
    "buy now",
    "subscribe this",
    "click this",
    # Real-world additions
    "click here",
    "link in bio",
    "check my bio",
    "work from home",
    "passive income",
    "free gift",
    "claim your prize",
    "you won",
    "crypto giveaway",
    "limited time offer",
    "act now",
    "dm me",
    "sub4sub",
    "100% free",}
comment=input("enter the comment")
comment=comment.lower()
detect=any(keyword in comment for keyword in spam_keyword )
if detect:
    print("This comment is spam.")
else:
    print("This comment is not spam.")
