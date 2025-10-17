import reflex as rx

ICON_STYLE = {"stroke_width": 2, "size": 20}
BASE_BUTTON_STYLE = "p-2 rounded-lg transition-colors duration-200"
SIDEBAR_STYLES = {
    "light": {
        "bg": "#ffffff",
        "border_color": "border-gray-200",
        "text_color": "text-gray-600",
        "hover_bg": "hover:bg-gray-100",
        "active_bg": "bg-blue-50",
        "active_text": "text-blue-600",
        "icon_color": "text-gray-500",
        "active_icon_color": "text-blue-600",
        "title_color": "text-gray-800",
    },
    "dark": {
        "bg": "#1a1a1a",
        "border_color": "border-gray-700",
        "text_color": "text-gray-400",
        "hover_bg": "hover:bg-gray-800",
        "active_bg": "bg-blue-900/50",
        "active_text": "text-blue-300",
        "icon_color": "text-gray-500",
        "active_icon_color": "text-blue-400",
        "title_color": "text-gray-200",
    },
}
HEADER_STYLES = {
    "light": {
        "bg": "rgba(248, 249, 252, 0.8)",
        "border_color": "border-gray-200",
        "icon_color": "text-gray-500",
        "hover_bg": "hover:bg-gray-200",
    },
    "dark": {
        "bg": "rgba(26, 26, 26, 0.8)",
        "border_color": "border-gray-700",
        "icon_color": "text-gray-400",
        "hover_bg": "hover:bg-gray-700",
    },
}
DROPDOWN_STYLES = {
    "light": "bg-white border-gray-200 text-gray-700",
    "dark": "bg-gray-800 border-gray-700 text-gray-300",
}
LOGIN_STYLES = {
    "light": {
        "bg": "bg-gray-50",
        "card_bg": "bg-white",
        "text_color": "text-gray-800",
        "input_bg": "bg-gray-50",
        "input_border": "border-gray-300",
        "focus_ring": "focus:ring-blue-500",
        "link_color": "text-blue-600",
    },
    "dark": {
        "bg": "bg-gray-900",
        "card_bg": "bg-gray-800",
        "text_color": "text-gray-200",
        "input_bg": "bg-gray-700",
        "input_border": "border-gray-600",
        "focus_ring": "focus:ring-blue-500",
        "link_color": "text-blue-400",
    },
}