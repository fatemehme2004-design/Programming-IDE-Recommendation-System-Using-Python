language = input("please enter your programming language(c#,c++,python,javascript,php :)").lower()
print("_____________________________________")
if language == "c#":
    print("suggest IDE : ViSual studio , Rider")
elif language == "c++":
    print("suggest IDE : Visuall studio , Clion")
elif language == "python":
    print("suggest IDE : Pycharm , VS code")
elif language == "javascript":
    print("suggest IDE : VS code , webstorm")
elif language == "php":
    print("suggest IDE : phpstorm , VS code")
else:
    print("notepad++")