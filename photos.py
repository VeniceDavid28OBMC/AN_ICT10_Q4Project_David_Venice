from pyscript import document


class Photo:
    def __init__(self, student, caption, data_url):
        self.student = student
        self.caption = caption
        self.data_url = data_url

    def card(self):
        return (
            "<div class='card'>"
            f"<img src='{self.data_url}' alt='{self.student}'>"
            f"<p><strong>{self.student}</strong>: {self.caption}</p>"
            "</div>"
        )

photos = [
    Photo("Public Speaking Competition", "Students showcased confidence and communication skills through formal speeches and impromptu speaking.", "images/public.jpg"),
    Photo("Ateneo Model United Nations", "A simulation of international diplomacy where students represented countries and debated global issues.", "images/amun.jpg"),
    Photo("UP Diliman Ped Xing", "An academic field experience that allowed students debate politcal topics.", "images/pedxing.jpg"),
    Photo("Food Fair", "A school event featuring student-run food booths, promoting creativity and entrepreneurship.", "images/foodfair.jpg"),
    Photo("AJ Kalinga Outreach", "A community outreach program focused on helping and sharing support with local communities.", "images/aj.jpg"),
    Photo("Christmas Party", "A festive celebration filled with games, performances, and class bonding activities.", "images/christmas.jpg"),
    Photo("Intramurals", "A sports event highlighting teamwork, athletic skills, and school spirit among students.", "images/intrams.jpg"),
]


def show_photos(event=None):
    gallery = document.getElementById("gallery")
    gallery.innerHTML = ""

    for p in photos:
        gallery.innerHTML += p.card()


show_photos()