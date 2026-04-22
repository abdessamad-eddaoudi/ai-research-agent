import os

def get_existing_report(topic):

    folder = "delivery"
    filename = topic.replace(" ","_") + ".pdf"
    path = os.path.join(folder, filename)

    if os.path.exists(path):
        return path
    
    return None