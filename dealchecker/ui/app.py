from pathlib import Path

from kivy.app import App
from kivy.core.window import Window
from kivy.lang import Builder
from kivy.metrics import sp
from kivy.properties import NumericProperty, StringProperty
from kivy.resources import resource_add_path
from kivy.uix.screenmanager import Screen

from dealchecker.core.calc import evaluate_deal
from dealchecker.core.model import DealInputs


# Palette (approx. from your logo)
BG = (1.00, 0.98, 0.98, 1)          # off white
PRIMARY = (0.92, 0.53, 0.36, 1)     # orange
SECONDARY = (0.84, 0.42, 0.27, 1)   # darker orange
TEXT_DARK = (0.35, 0.14, 0.06, 1)   # dark brown
CARD = (0.99, 0.97, 0.96, 1)        # soft card background
CARD_WHITE = (1.00, 1.00, 1.00, 1)  # white card background

# Decision threshold used internally (keeps BUY/SKIP without showing "target profit" in UI)
DECISION_MIN_PROFIT_EUR = 5.0


KV = r"""
#:import dp kivy.metrics.dp

<VAButton@Button>:
    background_normal: ""
    background_down: ""
    color: app.TEXT_DARK
    font_size: app.fs(16)
    bold: True
    size_hint_y: None
    height: dp(52)
    canvas.before:
        Color:
            rgba: app.PRIMARY
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [18,]

<VACardButton@Button>:
    background_normal: ""
    background_down: ""
    color: app.TEXT_DARK
    font_size: app.fs(14)
    bold: True
    size_hint_y: None
    height: dp(52)
    canvas.before:
        Color:
            rgba: app.CARD_WHITE
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [18,]
        Color:
            rgba: app.SECONDARY
        Line:
            width: 1.2
            rounded_rectangle: (self.x, self.y, self.width, self.height, 18)

<SmallActionButton@Button>:
    background_normal: ""
    background_down: ""
    color: app.TEXT_DARK
    font_size: app.fs(13)
    bold: True
    size_hint_y: None
    height: dp(46)
    canvas.before:
        Color:
            rgba: app.CARD
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [16,]
        Color:
            rgba: app.SECONDARY
        Line:
            width: 1.0
            rounded_rectangle: (self.x, self.y, self.width, self.height, 16)

# Rounded TextInput (soft curve) + quick replace defaults:
# - focus: clears if text == default_text
# - blur: restores default_text if empty
<VATextInput@TextInput>:
    default_text: ""
    multiline: False
    input_filter: "float"
    background_normal: ""
    background_active: ""
    background_color: 0, 0, 0, 0
    foreground_color: app.TEXT_DARK
    cursor_color: app.TEXT_DARK
    padding: dp(12), dp(12), dp(12), dp(12)
    font_size: app.fs(13)
    size_hint_y: None
    height: dp(44)
    write_tab: False
    on_focus:
        app.on_input_focus(self, self.focus)
    canvas.before:
        Color:
            rgba: 1, 1, 1, 1
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [14,]
        Color:
            rgba: app.SECONDARY
        Line:
            width: 1.0
            rounded_rectangle: (self.x, self.y, self.width, self.height, 14)

<TopBar@BoxLayout>:
    size_hint_y: None
    height: dp(54)
    padding: dp(10), dp(8)
    spacing: dp(10)
    canvas.before:
        Color:
            rgba: app.BG
        Rectangle:
            pos: self.pos
            size: self.size


<HomeScreen>:
    name: "home"

    BoxLayout:
        orientation: "vertical"
        padding: dp(18)
        spacing: dp(14)
        canvas.before:
            Color:
                rgba: app.BG
            Rectangle:
                pos: self.pos
                size: self.size

        Widget:
            size_hint_y: 0.22

        Image:
            source: "logo.png"
            size_hint: (1, None)
            height: dp(190)
            allow_stretch: True
            keep_ratio: True
            mipmap: True

        Label:
            text: "Vintage Agora"
            color: app.TEXT_DARK
            font_size: app.fs(22)
            bold: True
            size_hint_y: None
            height: dp(34)

        Label:
            text: "Fast deal checks for eBay resale"
            color: app.TEXT_DARK
            font_size: app.fs(14)
            size_hint_y: None
            height: dp(24)

        Widget:
            size_hint_y: 0.14

        VACardButton:
            text: "Flea Market Deals"
            on_release: app.root.current = "deals"

        VACardButton:
            text: "Day Budget"
            on_release: app.root.current = "budget"

        VAButton:
            text: "More Coming soon"
            on_release: None

        Widget:
            size_hint_y: 0.20


<BudgetScreen>:
    name: "budget"

    BoxLayout:
        orientation: "vertical"
        canvas.before:
            Color:
                rgba: app.BG
            Rectangle:
                pos: self.pos
                size: self.size

        TopBar:
            Button:
                text: "Back"
                size_hint_x: None
                width: dp(90)
                background_normal: ""
                background_down: ""
                color: app.SECONDARY
                bold: True
                on_release: app.root.current = "home"
                canvas.before:
                    Color:
                        rgba: 1, 1, 1, 1
                    RoundedRectangle:
                        pos: self.pos
                        size: self.size
                        radius: [18,]
                    Color:
                        rgba: app.SECONDARY
                    Line:
                        rounded_rectangle: (self.x, self.y, self.width, self.height, 18)
                        width: 1.1

            Label:
                text: "Day Budget"
                color: app.TEXT_DARK
                bold: True
                font_size: app.fs(16)

            Widget:

        BoxLayout:
            orientation: "vertical"
            padding: dp(16)
            spacing: dp(14)

            BoxLayout:
                orientation: "vertical"
                padding: dp(14)
                spacing: dp(10)
                size_hint_y: None
                height: self.minimum_height
                canvas.before:
                    Color:
                        rgba: app.CARD_WHITE
                    RoundedRectangle:
                        pos: self.pos
                        size: self.size
                        radius: [22,]

                Label:
                    text: "Set your budget for today"
                    color: app.TEXT_DARK
                    bold: True
                    font_size: app.fs(15)
                    size_hint_y: None
                    height: dp(26)

                GridLayout:
                    cols: 2
                    spacing: dp(10)
                    row_default_height: dp(44)
                    row_force_default: True
                    size_hint_y: None
                    height: self.minimum_height

                    Label:
                        text: "Daily budget"
                        color: app.TEXT_DARK
                        halign: "left"
                        valign: "middle"
                        text_size: self.size
                        font_size: app.fs(13)

                    VATextInput:
                        text: root.budget_text
                        default_text: "50.00"
                        on_text: root.budget_text = self.text

                Label:
                    text: root.budget_status_text
                    color: app.TEXT_DARK
                    font_size: app.fs(13)
                    size_hint_y: None
                    height: dp(22)

                GridLayout:
                    cols: 2
                    spacing: dp(10)
                    size_hint_y: None
                    height: dp(46)

                    SmallActionButton:
                        text: "Start day"
                        on_release: root.start_day()

                    SmallActionButton:
                        text: "Apply budget only"
                        on_release: root.apply_budget_only()

            Label:
                text: "Tip: Use 'Start day' before the flea market. Use this page again if you need to correct the remaining money."
                color: app.TEXT_DARK
                font_size: app.fs(12)
                halign: "left"
                valign: "top"
                text_size: self.size


<DealsScreen>:
    name: "deals"

    BoxLayout:
        orientation: "vertical"
        canvas.before:
            Color:
                rgba: app.BG
            Rectangle:
                pos: self.pos
                size: self.size

        TopBar:
            Button:
                text: "Back"
                size_hint_x: None
                width: dp(90)
                background_normal: ""
                background_down: ""
                color: app.SECONDARY
                bold: True
                on_release: app.root.current = "home"
                canvas.before:
                    Color:
                        rgba: 1, 1, 1, 1
                    RoundedRectangle:
                        pos: self.pos
                        size: self.size
                        radius: [18,]
                    Color:
                        rgba: app.SECONDARY
                    Line:
                        rounded_rectangle: (self.x, self.y, self.width, self.height, 18)
                        width: 1.1

            Label:
                text: "Flea Market Deals"
                color: app.TEXT_DARK
                bold: True
                font_size: app.fs(16)

            Button:
                text: "Budget"
                size_hint_x: None
                width: dp(90)
                background_normal: ""
                background_down: ""
                color: app.SECONDARY
                bold: True
                on_release: app.root.current = "budget"
                canvas.before:
                    Color:
                        rgba: 1, 1, 1, 1
                    RoundedRectangle:
                        pos: self.pos
                        size: self.size
                        radius: [18,]
                    Color:
                        rgba: app.SECONDARY
                    Line:
                        rounded_rectangle: (self.x, self.y, self.width, self.height, 18)
                        width: 1.1

        ScrollView:
            do_scroll_x: False

            BoxLayout:
                orientation: "vertical"
                size_hint_y: None
                height: self.minimum_height
                padding: dp(16)
                spacing: dp(14)

                # Inputs card
                BoxLayout:
                    orientation: "vertical"
                    padding: dp(14)
                    spacing: dp(10)
                    size_hint_y: None
                    height: self.minimum_height
                    canvas.before:
                        Color:
                            rgba: app.CARD
                        RoundedRectangle:
                            pos: self.pos
                            size: self.size
                            radius: [22,]

                    Label:
                        text: "Inputs"
                        color: app.TEXT_DARK
                        bold: True
                        font_size: app.fs(15)
                        size_hint_y: None
                        height: dp(26)

                    GridLayout:
                        cols: root.cols
                        spacing: dp(10)
                        row_default_height: dp(44)
                        row_force_default: True
                        size_hint_y: None
                        height: self.minimum_height

                        Label:
                            text: "Buy price"
                            color: app.TEXT_DARK
                            halign: "left"
                            valign: "middle"
                            text_size: self.size
                            font_size: app.fs(13)
                        VATextInput:
                            text: root.buy_text
                            default_text: "3"
                            on_text: root.buy_text = self.text; root.recalc()

                        Label:
                            text: "Resell price"
                            color: app.TEXT_DARK
                            halign: "left"
                            valign: "middle"
                            text_size: self.size
                            font_size: app.fs(13)
                        VATextInput:
                            text: root.sell_text
                            default_text: "12"
                            on_text: root.sell_text = self.text; root.recalc()

                        Label:
                            text: "Shipping"
                            color: app.TEXT_DARK
                            halign: "left"
                            valign: "middle"
                            text_size: self.size
                            font_size: app.fs(13)
                        VATextInput:
                            text: root.ship_text
                            default_text: "5.11"
                            on_text: root.ship_text = self.text; root.recalc()

                        Label:
                            text: "Packaging"
                            color: app.TEXT_DARK
                            halign: "left"
                            valign: "middle"
                            text_size: self.size
                            font_size: app.fs(13)
                        VATextInput:
                            text: root.p_text
                            default_text: "0.80"
                            on_text: root.p_text = self.text; root.recalc()

                    Label:
                        text: root.budget_status_text
                        color: app.TEXT_DARK
                        font_size: app.fs(13)
                        size_hint_y: None
                        height: dp(22)

                # Results card
                BoxLayout:
                    orientation: "vertical"
                    padding: dp(16)
                    spacing: dp(10)
                    size_hint_y: None
                    height: dp(320)
                    canvas.before:
                        Color:
                            rgba: app.CARD_WHITE
                        RoundedRectangle:
                            pos: self.pos
                            size: self.size
                            radius: [22,]

                    Label:
                        text: "Expected Profit"
                        color: app.TEXT_DARK
                        bold: True
                        font_size: app.fs(15)
                        size_hint_y: None
                        height: dp(26)

                    Label:
                        text: root.profit_text
                        color: app.TEXT_DARK
                        font_size: app.fs(34)
                        bold: True
                        size_hint_y: None
                        height: dp(56)

                    Label:
                        text: root.decision_text
                        color: app.SECONDARY
                        font_size: app.fs(22)
                        bold: True
                        size_hint_y: None
                        height: dp(40)

                    Label:
                        text: root.details_text
                        color: app.TEXT_DARK
                        halign: "left"
                        valign: "top"
                        text_size: self.size
                        font_size: app.fs(13)

                    SmallActionButton:
                        text: "Bought it"
                        on_release: root.bought_it()

ScreenManager:
    HomeScreen:
    BudgetScreen:
    DealsScreen:
"""


def to_float(s: str) -> float:
    try:
        s = (s or "").replace(",", ".").strip()
        return float(s) if s else 0.0
    except Exception:
        return 0.0


class HomeScreen(Screen):
    pass


class BudgetScreen(Screen):
    budget_text = StringProperty("50.00")
    budget_status_text = StringProperty("Daily budget: €50.00 | Remaining today: €50.00 | Spent today: €0.00")

    def on_enter(self, *args):
        app = App.get_running_app()
        self.budget_text = f"{app.daily_budget:.2f}"
        self._update_status()

    def _update_status(self):
        app = App.get_running_app()
        self.budget_status_text = (
            f"Daily budget: €{app.daily_budget:.2f} | "
            f"Remaining today: €{app.remaining_budget:.2f} | "
            f"Spent today: €{app.spent_today:.2f}"
        )

    def apply_budget_only(self):
        app = App.get_running_app()
        b = to_float(self.budget_text)
        if b <= 0:
            return
        app.daily_budget = b
        self._update_status()

    def start_day(self):
        app = App.get_running_app()
        b = to_float(self.budget_text)
        if b <= 0:
            return
        app.daily_budget = b
        app.remaining_budget = b
        app.spent_today = 0.0
        self._update_status()


class DealsScreen(Screen):
    cols = NumericProperty(2)

    buy_text = StringProperty("3")
    sell_text = StringProperty("12")
    ship_text = StringProperty("5.11")   # used for both ship_charged and ship_cost
    p_text = StringProperty("0.80")

    budget_status_text = StringProperty("Remaining today: €50.00 | Spent today: €0.00")

    profit_text = StringProperty("€0.00")
    decision_text = StringProperty("Recommendation: -")
    details_text = StringProperty("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        Window.bind(size=self._on_window_resize)
        self._on_window_resize(Window, Window.size)

    def _on_window_resize(self, *_):
        self.cols = 2 if Window.width >= 600 else 1

    def on_enter(self, *args):
        self._update_budget_status()
        self.recalc()

    def _update_budget_status(self):
        app = App.get_running_app()
        self.budget_status_text = (
            f"Remaining today: €{app.remaining_budget:.2f} | Spent today: €{app.spent_today:.2f}"
        )

    def bought_it(self):
        app = App.get_running_app()
        buy = to_float(self.buy_text)
        if buy <= 0:
            return
        if app.remaining_budget <= 0:
            return
        spend = min(buy, app.remaining_budget)
        app.remaining_budget -= spend
        app.spent_today += spend
        self._update_budget_status()
        self.recalc()

    def recalc(self):
        ship = to_float(self.ship_text)
        packaging = to_float(self.p_text)

        inp = DealInputs(
            buy_price=to_float(self.buy_text),
            sell_price=to_float(self.sell_text),
            ship_charged=ship,
            ship_cost=ship,
            packaging=packaging,
            target_profit=DECISION_MIN_PROFIT_EUR,  # internal, not shown in UI
        )

        out = evaluate_deal(inp)

        # Money back when sold (net payout)
        net_payout = out.total_charged - out.fee - ship - packaging

        self.profit_text = f"€{out.profit:.2f}"
        self.decision_text = f"Recommendation: {out.decision}"

        # Reordered by decision relevance
        self.details_text = (
            f"Offer up to (to earn €{DECISION_MIN_PROFIT_EUR:.0f}): €{out.max_buy:.2f}\n"
            f"You get back when sold: €{net_payout:.2f}\n"
            f"eBay Fee: €{out.fee:.2f}\n"
            f"Total buyer pays: €{out.total_charged:.2f}"
        )


class DealCheckerApp(App):
    BG = BG
    PRIMARY = PRIMARY
    SECONDARY = SECONDARY
    TEXT_DARK = TEXT_DARK
    CARD = CARD
    CARD_WHITE = CARD_WHITE

    # Day budget state (set before market, then decreases)
    daily_budget = NumericProperty(50.0)
    remaining_budget = NumericProperty(50.0)
    spent_today = NumericProperty(0.0)

    def fs(self, base: float) -> float:
        w = float(Window.width or 400.0)
        scale = w / 400.0
        scale = max(0.85, min(1.25, scale))
        return sp(base * scale)

    def on_input_focus(self, widget, focused: bool):
        """
        Fast entry behavior:
        - when focusing a field that still has its default, clear it
        - when leaving an empty field, restore its default
        """
        try:
            default = (getattr(widget, "default_text", "") or "").strip()
            current = (widget.text or "").strip()

            if focused:
                if default and current == default:
                    widget.text = ""
            else:
                if default and current == "":
                    widget.text = default
        except Exception:
            # Never crash due to UI helpers
            return

    def build(self):
        project_root = Path(__file__).resolve().parents[2]
        assets_dir = project_root / "assets"
        resource_add_path(str(assets_dir))
        return Builder.load_string(KV)


if __name__ == "__main__":
    DealCheckerApp().run()
