from flask import Flask, render_template

app = Flask(
    __name__,
    static_folder="public",
    static_url_path=""
)

COMMISSION_FORM_URL = "https://docs.google.com/forms/d/1bYs78Cqnlo5k7U38rH_MGoZZxYja5dneQ4D7BNjPIMs/viewform"
VOLUNTEER_FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSf_tyEvDfEuydYH_9z5Dsof82SRR8Ev2TCQUYJtFFAQnNZ6Pg/viewform?fbclid=PAZXh0bgNhZW0CMTEAcGRvZgJzcnRjBmFwcF9pZA85MzY2MTk3NDMzOTI0NTkAAacruamPnU5d8Vfo-uSplcZHBD5fR_U_jXDT8yfdup420ZSRvOx3ned6tmiAAw_aem_QvaAjQD1ftUhzJ6IR9hIQg"
INSTAGRAM_HANDLE = "studiosozo_mv"
CONTACT_EMAIL = "studiosozo.mv@gmail.com"

def get_works():
    return [
        "images/works/1.png",
        "images/works/2.png",
        "images/works/3.png",
        "images/works/4.png",
        "images/works/5.png",
        "images/works/6.png",
        "images/works/7.png",
        "images/works/8.png",
    ]

@app.context_processor
def site_info():
    return dict(
        instagram=INSTAGRAM_HANDLE,
        email=CONTACT_EMAIL,
        commission_url=COMMISSION_FORM_URL,
        volunteer_url=VOLUNTEER_FORM_URL,
    )


@app.route("/")
def index():
    return render_template("index.html", works=get_works())


@app.route("/contact")
def contact():
    return render_template("contact.html")


if __name__ == "__main__":
    app.run(debug=True, port=5000)
