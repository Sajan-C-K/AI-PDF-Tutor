def real_world_example(question, answer):
    q = question.lower()
    a = answer.lower()

    if "encryption" in a:
        return (
            "Imagine sending a private message in a locked box. "
            "Only the person with the key can open and read it. "
            "Encryption works the same way for digital data."
        )

    if "machine learning" in a:
        return (
            "Like teaching a child to recognize fruits by showing many pictures. "
            "Over time, the child learns patterns. "
            "Machine learning systems learn in a similar way from data."
        )

    if "cloud" in a:
        return (
            "Instead of saving files on one computer, "
            "you store them on Google Drive so you can access them from anywhere. "
            "That is how cloud computing works."
        )

    if "database" in a:
        return (
            "Think of a database like a digital filing cabinet. "
            "Instead of physical folders, data is organized in tables. "
            "You can quickly search and retrieve what you need."
        )

    if "api" in a:
        return (
            "An API is like a waiter in a restaurant. "
            "You tell the waiter (API) what you want, and they fetch it from the kitchen (server). "
            "You don't see the kitchen's complexity."
        )

    if "algorithm" in a:
        return (
            "An algorithm is like a recipe for cooking. "
            "Follow the steps in order, and you get the desired result consistently. "
            "Computers use algorithms to solve problems step-by-step."
        )

    if "authentication" in a:
        return (
            "Authentication is like showing your ID at a bank. "
            "The bank verifies it's really you before giving you access to your account. "
            "Websites do the same with passwords and login systems."
        )

    if "data structure" in a:
        return (
            "A data structure is like different ways to organize books on a shelf. "
            "Arrays are like books in a row, linked lists are books connected by chains, "
            "and trees branch out like a family tree."
        )

    return (
        "Think of this concept like something you use daily, "
        "where information is organized, reused, and accessed when needed."
    )
