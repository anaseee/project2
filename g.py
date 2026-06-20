from roboflow import Roboflow
rf = Roboflow(api_key="zYox6VLZyYr7L24fi8yL")
project = rf.workspace("anase4codes").project("cats-dogsv2-p1fjm")
version = project.version(1)
dataset = version.download("yolov8")
                