"""
Hamza Khan Portfolio — KivyMD Mobile App
Mirrors the 4 pages: Home, About, Services, Contact
Run: python mobile/main.py
"""

from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, SlideTransition
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.snackbar import MDSnackbar
from kivymd.uix.label import MDLabel


# ──────────────────────────────────────────────────────────────────────────────
# KV string — loaded inline so the app is a single Python file
# ──────────────────────────────────────────────────────────────────────────────

KV = """
#:import SlideTransition kivy.uix.screenmanager.SlideTransition

<NavDrawerItem@TwoLineListItem>:
    divider: None


ScreenManager:
    transition: SlideTransition()
    HomeScreen:
    AboutScreen:
    ServicesScreen:
    ContactScreen:


# ─────────────────────────  HOME  ─────────────────────────
<HomeScreen>:
    name: "home"
    MDBoxLayout:
        orientation: "vertical"

        # Top app bar
        MDTopAppBar:
            title: "Hamza Khan"
            elevation: 4
            right_action_items:
                [["briefcase", lambda x: app.go_to("services")],
                 ["email", lambda x: app.go_to("contact")]]

        # Scrollable content
        ScrollView:
            MDBoxLayout:
                orientation: "vertical"
                padding: "20dp"
                spacing: "16dp"
                adaptive_height: True

                # Avatar placeholder
                MDBoxLayout:
                    orientation: "vertical"
                    adaptive_height: True
                    padding: "10dp"
                    spacing: "8dp"

                    MDIcon:
                        icon: "account-circle"
                        halign: "center"
                        theme_text_color: "Custom"
                        text_color: app.theme_cls.primary_color
                        font_size: "80sp"

                    MDLabel:
                        text: "Hamza Khan"
                        halign: "center"
                        font_style: "H5"
                        theme_text_color: "Primary"
                        adaptive_height: True

                    MDLabel:
                        text: "ERP · AI/ML · Web Developer · IT Professional"
                        halign: "center"
                        font_style: "Caption"
                        theme_text_color: "Secondary"
                        adaptive_height: True

                MDDivider:

                # Stats row
                MDBoxLayout:
                    adaptive_height: True
                    spacing: "10dp"
                    padding: "0dp", "8dp"

                    MDCard:
                        orientation: "vertical"
                        padding: "12dp"
                        radius: [12,]
                        size_hint_x: 1

                        MDLabel:
                            text: "5+"
                            halign: "center"
                            font_style: "H6"
                            theme_text_color: "Custom"
                            text_color: app.theme_cls.primary_color
                            adaptive_height: True
                        MDLabel:
                            text: "Years Exp."
                            halign: "center"
                            font_style: "Caption"
                            theme_text_color: "Secondary"
                            adaptive_height: True

                    MDCard:
                        orientation: "vertical"
                        padding: "12dp"
                        radius: [12,]
                        size_hint_x: 1

                        MDLabel:
                            text: "20+"
                            halign: "center"
                            font_style: "H6"
                            theme_text_color: "Custom"
                            text_color: app.theme_cls.primary_color
                            adaptive_height: True
                        MDLabel:
                            text: "Projects"
                            halign: "center"
                            font_style: "Caption"
                            theme_text_color: "Secondary"
                            adaptive_height: True

                    MDCard:
                        orientation: "vertical"
                        padding: "12dp"
                        radius: [12,]
                        size_hint_x: 1

                        MDLabel:
                            text: "4"
                            halign: "center"
                            font_style: "H6"
                            theme_text_color: "Custom"
                            text_color: app.theme_cls.primary_color
                            adaptive_height: True
                        MDLabel:
                            text: "Certifications"
                            halign: "center"
                            font_style: "Caption"
                            theme_text_color: "Secondary"
                            adaptive_height: True

                MDDivider:

                # Skills heading
                MDLabel:
                    text: "Core Skills"
                    font_style: "H6"
                    theme_text_color: "Primary"
                    adaptive_height: True

                # Skill chips
                MDBoxLayout:
                    adaptive_height: True
                    flex_wrap: True
                    spacing: "8dp"

                    MDChip:
                        text: "ERP / Odoo"
                        icon_right: "server"
                        on_release: None

                    MDChip:
                        text: "AI / ML"
                        icon_right: "brain"
                        on_release: None

                    MDChip:
                        text: "Flask"
                        icon_right: "flask"
                        on_release: None

                    MDChip:
                        text: "Linux & SQL"
                        icon_right: "database"
                        on_release: None

                    MDChip:
                        text: "GitHub"
                        icon_right: "github"
                        on_release: None

                    MDChip:
                        text: "Graphic Design"
                        icon_right: "palette"
                        on_release: None

                MDDivider:

                # CTA buttons
                MDRaisedButton:
                    text: "View My Services"
                    icon: "briefcase-outline"
                    size_hint_x: 1
                    on_release: app.go_to("services")

                MDOutlinedButton:
                    text: "Contact Me"
                    icon: "email-outline"
                    size_hint_x: 1
                    on_release: app.go_to("contact")

        # Bottom navigation
        MDBottomNavigation:
            id: "bottom_nav"
            selected_color_background: "lightblue"

            MDBottomNavigationItem:
                name: "nav_home"
                text: "Home"
                icon: "home"
                on_tab_press: app.go_to("home")

            MDBottomNavigationItem:
                name: "nav_about"
                text: "About"
                icon: "account"
                on_tab_press: app.go_to("about")

            MDBottomNavigationItem:
                name: "nav_services"
                text: "Services"
                icon: "briefcase"
                on_tab_press: app.go_to("services")

            MDBottomNavigationItem:
                name: "nav_contact"
                text: "Contact"
                icon: "email"
                on_tab_press: app.go_to("contact")


# ─────────────────────────  ABOUT  ─────────────────────────
<AboutScreen>:
    name: "about"
    MDBoxLayout:
        orientation: "vertical"

        MDTopAppBar:
            title: "About Me"
            elevation: 4
            left_action_items: [["arrow-left", lambda x: app.go_to("home")]]

        ScrollView:
            MDBoxLayout:
                orientation: "vertical"
                padding: "20dp"
                spacing: "14dp"
                adaptive_height: True

                MDLabel:
                    text: "Professional Summary"
                    font_style: "H6"
                    theme_text_color: "Custom"
                    text_color: app.theme_cls.primary_color
                    adaptive_height: True

                MDLabel:
                    text:
                        "I serve as Office/IT Assistant in the HR Department at GIK Institute, "
                        "specialising in ERP, Odoo, e-Office, and website management. "
                        "I am expanding expertise in Machine Learning, LLMs, and Fake News Detection."
                    theme_text_color: "Secondary"
                    adaptive_height: True

                MDDivider:

                MDLabel:
                    text: "Experience"
                    font_style: "H6"
                    theme_text_color: "Custom"
                    text_color: app.theme_cls.primary_color
                    adaptive_height: True

                MDCard:
                    padding: "14dp"
                    radius: [12,]
                    adaptive_height: True
                    orientation: "vertical"
                    spacing: "4dp"

                    MDLabel:
                        text: "GIK Institute — ERP/Odoo Manager"
                        font_style: "Subtitle1"
                        adaptive_height: True
                    MDLabel:
                        text: "Dec 2023 – Present | Topi, Swabi"
                        font_style: "Caption"
                        theme_text_color: "Secondary"
                        adaptive_height: True

                MDCard:
                    padding: "14dp"
                    radius: [12,]
                    adaptive_height: True
                    orientation: "vertical"
                    spacing: "4dp"

                    MDLabel:
                        text: "GTVC — Computer Teacher"
                        font_style: "Subtitle1"
                        adaptive_height: True
                    MDLabel:
                        text: "Sep 2022 – Dec 2023 | KPK, Pakistan"
                        font_style: "Caption"
                        theme_text_color: "Secondary"
                        adaptive_height: True

                MDCard:
                    padding: "14dp"
                    radius: [12,]
                    adaptive_height: True
                    orientation: "vertical"
                    spacing: "4dp"

                    MDLabel:
                        text: "PICS — Compliance Officer & Graphic Designer"
                        font_style: "Subtitle1"
                        adaptive_height: True
                    MDLabel:
                        text: "Sep 2022 – Nov 2023 | Australia (Remote)"
                        font_style: "Caption"
                        theme_text_color: "Secondary"
                        adaptive_height: True

                MDCard:
                    padding: "14dp"
                    radius: [12,]
                    adaptive_height: True
                    orientation: "vertical"
                    spacing: "4dp"

                    MDLabel:
                        text: "FBM Solutions — ASP.NET Core Developer"
                        font_style: "Subtitle1"
                        adaptive_height: True
                    MDLabel:
                        text: "Mar 2021 – Sep 2022 | Islamabad, Pakistan"
                        font_style: "Caption"
                        theme_text_color: "Secondary"
                        adaptive_height: True

                MDDivider:

                MDLabel:
                    text: "Education"
                    font_style: "H6"
                    theme_text_color: "Custom"
                    text_color: app.theme_cls.primary_color
                    adaptive_height: True

                MDCard:
                    padding: "14dp"
                    radius: [12,]
                    adaptive_height: True
                    orientation: "vertical"
                    spacing: "4dp"

                    MDLabel:
                        text: "MS Computer Science — Qurtuba University"
                        font_style: "Subtitle1"
                        adaptive_height: True
                    MDLabel:
                        text: "Sep 2022 – Aug 2025"
                        font_style: "Caption"
                        theme_text_color: "Secondary"
                        adaptive_height: True

                MDCard:
                    padding: "14dp"
                    radius: [12,]
                    adaptive_height: True
                    orientation: "vertical"
                    spacing: "4dp"

                    MDLabel:
                        text: "BS Computer Science — Qurtuba University"
                        font_style: "Subtitle1"
                        adaptive_height: True
                    MDLabel:
                        text: "Nov 2017 – Oct 2021"
                        font_style: "Caption"
                        theme_text_color: "Secondary"
                        adaptive_height: True

                MDDivider:

                MDLabel:
                    text: "Publications"
                    font_style: "H6"
                    theme_text_color: "Custom"
                    text_color: app.theme_cls.primary_color
                    adaptive_height: True

                MDCard:
                    padding: "14dp"
                    radius: [12,]
                    adaptive_height: True

                    MDLabel:
                        text:
                            "[In Progress] A Machine Learning-based Fake News Classification "
                            "for Oil Gas Industry using Diverse News Datasets"
                        theme_text_color: "Secondary"
                        adaptive_height: True


# ─────────────────────────  SERVICES  ─────────────────────────
<ServicesScreen>:
    name: "services"
    MDBoxLayout:
        orientation: "vertical"

        MDTopAppBar:
            title: "Services"
            elevation: 4
            left_action_items: [["arrow-left", lambda x: app.go_to("home")]]

        ScrollView:
            MDBoxLayout:
                orientation: "vertical"
                padding: "20dp"
                spacing: "14dp"
                adaptive_height: True

                MDLabel:
                    text: "What I Offer"
                    font_style: "H5"
                    theme_text_color: "Custom"
                    text_color: app.theme_cls.primary_color
                    adaptive_height: True

                # Service cards
                MDCard:
                    padding: "16dp"
                    radius: [12,]
                    adaptive_height: True
                    orientation: "vertical"
                    spacing: "6dp"
                    MDBoxLayout:
                        adaptive_height: True
                        spacing: "8dp"
                        MDIcon:
                            icon: "server"
                            theme_text_color: "Custom"
                            text_color: 0, 0.48, 1, 1
                        MDLabel:
                            text: "ERP & Odoo Management"
                            font_style: "Subtitle1"
                            adaptive_height: True
                    MDLabel:
                        text: "Full-cycle ERP implementation, HR modules, e-Office automation, and ongoing support."
                        theme_text_color: "Secondary"
                        adaptive_height: True
                    MDTextButton:
                        text: "Request Service"
                        on_release: app.go_to("contact")

                MDCard:
                    padding: "16dp"
                    radius: [12,]
                    adaptive_height: True
                    orientation: "vertical"
                    spacing: "6dp"
                    MDBoxLayout:
                        adaptive_height: True
                        spacing: "8dp"
                        MDIcon:
                            icon: "code-tags"
                            theme_text_color: "Custom"
                            text_color: 0, 0.83, 0.67, 1
                        MDLabel:
                            text: "Web Development"
                            font_style: "Subtitle1"
                            adaptive_height: True
                    MDLabel:
                        text: "Flask & ASP.NET Core apps, responsive UI, RESTful APIs, database design."
                        theme_text_color: "Secondary"
                        adaptive_height: True
                    MDTextButton:
                        text: "Request Service"
                        on_release: app.go_to("contact")

                MDCard:
                    padding: "16dp"
                    radius: [12,]
                    adaptive_height: True
                    orientation: "vertical"
                    spacing: "6dp"
                    MDBoxLayout:
                        adaptive_height: True
                        spacing: "8dp"
                        MDIcon:
                            icon: "brain"
                            theme_text_color: "Custom"
                            text_color: 1, 0.84, 0, 1
                        MDLabel:
                            text: "AI / ML Solutions"
                            font_style: "Subtitle1"
                            adaptive_height: True
                    MDLabel:
                        text: "Fake-news detection, LLM integration, XGBoost pipelines, model deployment."
                        theme_text_color: "Secondary"
                        adaptive_height: True
                    MDTextButton:
                        text: "Request Service"
                        on_release: app.go_to("contact")

                MDCard:
                    padding: "16dp"
                    radius: [12,]
                    adaptive_height: True
                    orientation: "vertical"
                    spacing: "6dp"
                    MDBoxLayout:
                        adaptive_height: True
                        spacing: "8dp"
                        MDIcon:
                            icon: "school"
                            theme_text_color: "Custom"
                            text_color: 0.7, 0.53, 1, 1
                        MDLabel:
                            text: "Computer Training & Instruction"
                            font_style: "Subtitle1"
                            adaptive_height: True
                    MDLabel:
                        text: "Python, web dev workshops, MS Office, and customised corporate training."
                        theme_text_color: "Secondary"
                        adaptive_height: True
                    MDTextButton:
                        text: "Request Service"
                        on_release: app.go_to("contact")

                MDCard:
                    padding: "16dp"
                    radius: [12,]
                    adaptive_height: True
                    orientation: "vertical"
                    spacing: "6dp"
                    MDBoxLayout:
                        adaptive_height: True
                        spacing: "8dp"
                        MDIcon:
                            icon: "headphones"
                            theme_text_color: "Custom"
                            text_color: 1, 0.42, 0.42, 1
                        MDLabel:
                            text: "Administrative & IT Support"
                            font_style: "Subtitle1"
                            adaptive_height: True
                    MDLabel:
                        text: "Helpdesk, Linux admin, records management, compliance, and reporting."
                        theme_text_color: "Secondary"
                        adaptive_height: True
                    MDTextButton:
                        text: "Request Service"
                        on_release: app.go_to("contact")

                MDCard:
                    padding: "16dp"
                    radius: [12,]
                    adaptive_height: True
                    orientation: "vertical"
                    spacing: "6dp"
                    MDBoxLayout:
                        adaptive_height: True
                        spacing: "8dp"
                        MDIcon:
                            icon: "palette"
                            theme_text_color: "Custom"
                            text_color: 1, 0.62, 0.26, 1
                        MDLabel:
                            text: "Content Writing & Graphic Design"
                            font_style: "Subtitle1"
                            adaptive_height: True
                    MDLabel:
                        text: "Research papers, blog posts, brand identity, logos, and marketing materials."
                        theme_text_color: "Secondary"
                        adaptive_height: True
                    MDTextButton:
                        text: "Request Service"
                        on_release: app.go_to("contact")


# ─────────────────────────  CONTACT  ─────────────────────────
<ContactScreen>:
    name: "contact"
    MDBoxLayout:
        orientation: "vertical"

        MDTopAppBar:
            title: "Contact Me"
            elevation: 4
            left_action_items: [["arrow-left", lambda x: app.go_to("home")]]

        ScrollView:
            MDBoxLayout:
                orientation: "vertical"
                padding: "20dp"
                spacing: "14dp"
                adaptive_height: True

                MDLabel:
                    text: "Get In Touch"
                    font_style: "H5"
                    theme_text_color: "Custom"
                    text_color: app.theme_cls.primary_color
                    adaptive_height: True

                # Contact info
                MDCard:
                    padding: "16dp"
                    radius: [12,]
                    adaptive_height: True
                    orientation: "vertical"
                    spacing: "10dp"

                    MDBoxLayout:
                        adaptive_height: True
                        spacing: "8dp"
                        MDIcon:
                            icon: "phone"
                            theme_text_color: "Custom"
                            text_color: app.theme_cls.primary_color
                        MDLabel:
                            text: "+92 344 930 5001  |  +92 317 626 4091"
                            adaptive_height: True

                    MDBoxLayout:
                        adaptive_height: True
                        spacing: "8dp"
                        MDIcon:
                            icon: "email"
                            theme_text_color: "Custom"
                            text_color: app.theme_cls.primary_color
                        MDLabel:
                            text: "hamzamarwat46@gmail.com"
                            adaptive_height: True

                    MDBoxLayout:
                        adaptive_height: True
                        spacing: "8dp"
                        MDIcon:
                            icon: "map-marker"
                            theme_text_color: "Custom"
                            text_color: app.theme_cls.primary_color
                        MDLabel:
                            text: "I-10/2 Street 64, House #1669, Swabi, KPK, Pakistan"
                            adaptive_height: True

                MDDivider:

                MDLabel:
                    text: "Send a Message"
                    font_style: "H6"
                    theme_text_color: "Custom"
                    text_color: app.theme_cls.primary_color
                    adaptive_height: True

                MDTextField:
                    id: field_name
                    hint_text: "Your Full Name *"
                    icon_left: "account"
                    mode: "outlined"
                    required: True

                MDTextField:
                    id: field_email
                    hint_text: "Email Address *"
                    icon_left: "email"
                    mode: "outlined"
                    input_type: "mail"
                    required: True

                MDTextField:
                    id: field_subject
                    hint_text: "Subject *"
                    icon_left: "tag"
                    mode: "outlined"
                    required: True

                MDTextField:
                    id: field_message
                    hint_text: "Your Message *"
                    icon_left: "message"
                    mode: "outlined"
                    multiline: True
                    max_height: "160dp"
                    required: True

                MDRaisedButton:
                    text: "Send Message"
                    icon: "send"
                    size_hint_x: 1
                    on_release: app.send_message()

                MDDivider:

                MDLabel:
                    text: "Connect Online"
                    font_style: "H6"
                    theme_text_color: "Custom"
                    text_color: app.theme_cls.primary_color
                    adaptive_height: True

                MDBoxLayout:
                    adaptive_height: True
                    spacing: "12dp"

                    MDIconButton:
                        icon: "linkedin"
                        on_release: app.open_url("https://www.linkedin.com/in/hamzakhanprogrammer")

                    MDIconButton:
                        icon: "github"
                        on_release: app.open_url("https://github.com/hamzakhan280")

                    MDIconButton:
                        icon: "web"
                        on_release: app.open_url("https://hamza-khan-profile-summa-yxk50zx.gamma.site/")
"""


# ──────────────────────────────────────────────────────────────────────────────
# Screen classes
# ──────────────────────────────────────────────────────────────────────────────

class HomeScreen(MDScreen):
    pass


class AboutScreen(MDScreen):
    pass


class ServicesScreen(MDScreen):
    pass


class ContactScreen(MDScreen):
    pass


# ──────────────────────────────────────────────────────────────────────────────
# App class
# ──────────────────────────────────────────────────────────────────────────────

class HamzaPortfolioApp(MDApp):
    """Main KivyMD application class."""

    def build(self):
        # Theme configuration
        self.theme_cls.primary_palette   = "Blue"
        self.theme_cls.accent_palette    = "Amber"
        self.theme_cls.theme_style       = "Dark"
        self.title = "Hamza Khan Portfolio"
        return Builder.load_string(KV)

    # ── Navigation helper ──────────────────────────────────────────────────
    def go_to(self, screen_name: str):
        """Navigate to a named screen."""
        self.root.current = screen_name

    # ── URL opener ────────────────────────────────────────────────────────
    @staticmethod
    def open_url(url: str):
        """Open a URL in the system browser."""
        import webbrowser
        webbrowser.open(url)

    # ── Contact form submit ────────────────────────────────────────────────
    def send_message(self):
        """Validate and 'send' the contact form (demo — no real network call)."""
        try:
            screen  = self.root.get_screen("contact")
            scroll  = screen.children[0].children[0]          # ScrollView → MDBoxLayout
            content = scroll.children[0]                       # inner MDBoxLayout

            # Locate text fields by id set in KV
            name    = screen.ids.field_name.text.strip()
            email   = screen.ids.field_email.text.strip()
            subject = screen.ids.field_subject.text.strip()
            message = screen.ids.field_message.text.strip()
        except Exception:
            MDSnackbar(
                MDLabel(text="Could not read form fields."),
                y=20, pos_hint={"center_x": 0.5}, size_hint_x=0.9
            ).open()
            return

        # ─── Validation ───────────────────────────────────────────────────
        errors = []
        if len(name) < 2:
            errors.append("Name must be at least 2 characters.")
        if "@" not in email or "." not in email.split("@")[-1]:
            errors.append("Please enter a valid email address.")
        if len(subject) < 3:
            errors.append("Subject must be at least 3 characters.")
        if len(message) < 10:
            errors.append("Message must be at least 10 characters.")

        if errors:
            MDSnackbar(
                MDLabel(text=errors[0]),
                y=20, pos_hint={"center_x": 0.5}, size_hint_x=0.9,
                bg_color=(0.8, 0.2, 0.2, 1)
            ).open()
            return

        # ─── Success ──────────────────────────────────────────────────────
        # In a real app you would POST to the Flask backend here.
        MDSnackbar(
            MDLabel(text="✅ Message sent! Hamza will be in touch soon."),
            y=20, pos_hint={"center_x": 0.5}, size_hint_x=0.9,
            bg_color=(0.05, 0.6, 0.35, 1)
        ).open()

        # Clear fields
        screen.ids.field_name.text    = ""
        screen.ids.field_email.text   = ""
        screen.ids.field_subject.text = ""
        screen.ids.field_message.text = ""


# ──────────────────────────────────────────────────────────────────────────────
# Entry point
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    HamzaPortfolioApp().run()
