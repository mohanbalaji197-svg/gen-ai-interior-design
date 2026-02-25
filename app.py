import streamlit as st
from data import SAMPLE_PRODUCTS, CATEGORIES
from models import Room, CostItem
import pandas as pd
from ai_logic import SpaceAIEngine
import matplotlib.pyplot as plt

# Initialize SpaceAI Engine
ai_engine = SpaceAIEngine()

# Page configuration
st.set_page_config(
    page_title="SpaceAI - AI-Powered Interior Design",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for glassmorphism and premium look
st.markdown("""
    <style>
    .main {
        background: #0f172a;
        color: white;
    }
    .stApp {
        background: #0f172a;
    }
    [data-testid="stSidebar"] {
        background-color: #1e293b;
        border-right: 1px solid #334155;
    }
    .css-1d391kg {
        background-color: #1e293b;
    }
    .stMetric {
        background: rgba(255, 255, 255, 0.03);
        padding: 15px;
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    .stButton>button {
        border-radius: 12px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 20px rgba(0,0,0,0.2);
    }
    div.block-container {
        padding-top: 2rem;
    }
    h1, h2, h3 {
        color: #f8fafc;
        font-weight: 700;
    }
    .gradient-text {
        background: linear-gradient(90deg, #7B2FF7 0%, #00D2FF 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize Session State
if 'rooms' not in st.session_state:
    st.session_state.rooms = []
if 'cost_items' not in st.session_state:
    st.session_state.cost_items = []
if 'nav_index' not in st.session_state:
    st.session_state.nav_index = "Home"

# Sidebar Navigation
with st.sidebar:
    st.markdown('<h1 class="gradient-text">SpaceAI</h1>', unsafe_allow_html=True)
    st.write("AI-Powered Interior Design")
    st.divider()
    
    selected = st.radio(
        "Navigation",
        ["Home", "Scanner", "Design Studio", "Floor Plan", "Marketplace", "Cost Estimator", "House Mapper"],
        label_visibility="collapsed"
    )
    st.session_state.nav_index = selected
    
    st.write("")
    st.write("")
    st.write("---")
    st.info("Developed with ❤️ by SpaceAI Engineering Team")

# Main Content Routing
def main():
    if st.session_state.nav_index == "Home":
        show_home()
    elif st.session_state.nav_index == "Scanner":
        show_scanner()
    elif st.session_state.nav_index == "Design Studio":
        show_design_studio()
    elif st.session_state.nav_index == "Floor Plan":
        show_floor_plan()
    elif st.session_state.nav_index == "Marketplace":
        show_marketplace()
    elif st.session_state.nav_index == "Cost Estimator":
        show_cost_estimator()
    elif st.session_state.nav_index == "House Mapper":
        show_house_mapper()

# --- Page Implementations (Placeholders for now) ---

def show_home():
    st.markdown('<h2 class="gradient-text">Welcome to SpaceAI</h2>', unsafe_allow_html=True)
    
    # Stats row
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Rooms", len(st.session_state.rooms))
    with col2:
        st.metric("Items", len(st.session_state.cost_items))
    with col3:
        total_budget = sum(item.total for item in st.session_state.cost_items)
        st.metric("Budget", f"₹{total_budget:,.2f}")

    st.write("### Quick Actions")
    qcol1, qcol2, qcol3, qcol4 = st.columns(4)
    with qcol1:
        if st.button("📸 Scan Room", use_container_width=True):
            st.session_state.nav_index = "Scanner"
            st.rerun()
    with qcol2:
        if st.button("🏗️ Floor Plan", use_container_width=True):
            st.session_state.nav_index = "Floor Plan"
            st.rerun()
    with qcol3:
        if st.button("🎨 AI Design", use_container_width=True):
            st.session_state.nav_index = "Design Studio"
            st.rerun()
    with qcol4:
        if st.button("🗺️ House Map", use_container_width=True):
            st.session_state.nav_index = "House Mapper"
            st.rerun()

    st.write("### AI Project Insights")
    if st.session_state.rooms:
        total_area = sum(r.area_ft for r in st.session_state.rooms)
        predicted_cost = ai_engine.predict_cost(total_area, complexity=3, style="Modern")
        
        icol1, icol2 = st.columns(2)
        with icol1:
            st.info(f"**AI Prediction:** Estimated renovation cost for {total_area:.0f} sq ft is roughly **₹{predicted_cost:,.2f}**.")
        with icol2:
            st.success("**Tip:** Based on your current 0 items, you are saving 100% of your budget!")
    else:
        st.warning("Add a room scan to get AI cost predictions.")

    st.write("### Features")

def show_scanner():
    st.title("📸 Room Scanner")
    st.write("Simulating AR Room Scanner...")
    
    img_file = st.camera_input("Take a photo of your room")
    
    if img_file is not None:
        st.write("### AI Analysis Result")
        analysis = ai_engine.analyze_room_style_vibe(img_file)
        
        acol1, acol2 = st.columns([1, 2])
        with acol1:
            st.metric("Style Match", analysis['style'])
            st.metric("Confidence", f"{analysis['confidence']*100}%")
        with acol2:
            st.success(analysis['recommendation'])
            if st.button(f"Apply {analysis['style']} Design"):
                st.session_state.nav_index = "Design Studio"
                st.rerun()

    with st.expander("Add Room Manually", expanded=True):
        with st.form("add_room"):
            name = st.text_input("Room Name", placeholder="e.g. Master Bedroom")
            c1, c2, c3 = st.columns(3)
            length = c1.number_input("Length (ft)", min_value=1.0, value=12.0)
            width = c2.number_input("Width (ft)", min_value=1.0, value=10.0)
            height = c3.number_input("Height (ft)", min_value=1.0, value=10.0)
            
            d1, d2 = st.columns(2)
            doors = d1.number_input("Doors", min_value=0, value=1)
            windows = d2.number_input("Windows", min_value=0, value=1)
            
            if st.form_submit_button("Save Room"):
                new_room = Room(name=name, length_ft=length, width_ft=width, height_ft=height, doors=doors, windows=windows)
                st.session_state.rooms.append(new_room)
                st.success(f"Added {name}!")

    if st.session_state.rooms:
        st.write("### Scanned Rooms")
        for room in st.session_state.rooms:
            st.info(f"**{room.name}**: {room.length_ft}' x {room.width_ft}' x {room.height_ft}' | {room.area_ft} sq ft")

def show_marketplace():
    st.title("🛒 Live Marketplace")
    
    category = st.selectbox("Category", CATEGORIES)
    
    filtered_products = SAMPLE_PRODUCTS
    if category != "All":
        filtered_products = [p for p in SAMPLE_PRODUCTS if p.category == category]
    
    cols = st.columns(3)
    for i, product in enumerate(filtered_products):
        with cols[i % 3]:
            st.markdown(f"""
            <div style="background: rgba(255,255,255,0.05); padding: 15px; border-radius: 12px; margin-bottom: 20px; border: 1px solid rgba(255,255,255,0.1);">
                <h3>{product.icon} {product.name}</h3>
                <p style="color: #94a3b8;">{product.brand} · {product.category}</p>
                <h4 style="color: #10b981;">₹{product.price:,.0f}</h4>
                <p style="font-size: 0.9rem;">{product.description}</p>
                <div style="display: flex; gap: 10px; margin-top: 10px;">
                    <span style="background: #fbbf24; color: black; padding: 2px 8px; border-radius: 4px; font-size: 0.75rem; font-weight: bold;">{product.platform}</span>
                    <span style="color: #fbbf24;">⭐ {product.rating}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"Buy on {product.platform}", key=f"buy_{product.id}"):
                st.write(f"Redirecting to {product.external_url}...")
            if st.button(f"Add to Estimate", key=f"add_{product.id}"):
                item = CostItem(name=product.name, category=product.category, unit_price=product.price)
                st.session_state.cost_items.append(item)
                st.toast(f"Added {product.name} to estimate!")

def show_cost_estimator():
    st.title("📊 Smart Cost Estimator")
    
    if not st.session_state.cost_items:
        st.warning("No items in project yet. Go to Marketplace or add manually.")
        
    with st.expander("Add Custom Expense"):
        with st.form("custom_cost"):
            name = st.text_input("Expense Name")
            cat = st.selectbox("Category", ["Renovation", "Furniture", "Labour", "Materials", "Others"])
            price = st.number_input("Unit Price", min_value=0.0)
            qty = st.number_input("Quantity", min_value=1, value=1)
            if st.form_submit_button("Add Item"):
                st.session_state.cost_items.append(CostItem(name=name, category=cat, unit_price=price, quantity=qty))
                st.rerun()

    if st.session_state.cost_items:
        df = pd.DataFrame([
            {"Name": i.name, "Category": i.category, "Price": i.unit_price, "Qty": i.quantity, "Total": i.total}
            for i in st.session_state.cost_items
        ])
        st.table(df)
        
        total = df["Total"].sum()
        st.subheader(f"Total Project Cost: ₹{total:,.2f}")
        
        # Simple chart
        cat_total = df.groupby("Category")["Total"].sum()
        st.bar_chart(cat_total)
        
        if st.button("Export PDF Estimate"):
            st.info("PDF Generation feature: Downloading project_estimate.pdf...")

def show_design_studio():
    st.title("🎨 AI Design Studio")
    style = st.selectbox("Select Design Style", ["Modern", "Industrial", "Biophilic", "Minimalist", "Scandinavian"])
    
    st.write(f"Generating suggestions for **{style}** style...")
    
    # Mock suggestions
    suggestions = {
        "Modern": {
            "title": "Sleek Modernism",
            "desc": "Focus on clean lines, neutral colors, and functional furniture.",
            "palette": ["#2D3436", "#636E72", "#B2BEC3", "#DFE6E9"],
            "items": ["Modular Sofa", "Glass Coffee Table", "Track Lighting"]
        },
        "Biophilic": {
            "title": "Nature-Inspired Living",
            "desc": "Bring the outdoors in with plants, natural light, and organic materials.",
            "palette": ["#1B4332", "#2D6A4F", "#D8E2DC", "#FFE5D9"],
            "items": ["Indoor Palms", "Rattan Chairs", "Wooden Accents"]
        }
    }
    
    s = suggestions.get(style, suggestions["Modern"])
    
    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown(f"### {s['title']}")
        st.write(s['desc'])
        st.write("**Color Palette:**")
        palette_html = "".join([f'<div style="background:{c}; height:30px; width:100%; margin-bottom:5px; border-radius:5px;"></div>' for c in s['palette']])
        st.markdown(palette_html, unsafe_allow_html=True)
    
    with col2:
        st.write("**Recommended Elements:**")
        for item in s['items']:
            st.write(f"- {item}")
        
        st.write("**Suggested Marketplace Items:**")
        related_products = [p for p in SAMPLE_PRODUCTS if p.category == "Furniture"][:2]
        for p in related_products:
            st.button(f"View {p.name} (Matches {style} Style)", key=f"design_prod_{p.id}")
        
        st.image("https://images.unsplash.com/photo-1618221195710-dd6b41faaea6?auto=format&fit=crop&w=800&q=80", caption=f"{style} Interior Visual")

def show_floor_plan():
    st.title("🏗️ 2D/3D Floor Plan Builder")
    st.write("Draw and visualize your floor plan.")
    
    # Simple 2D drawing simulation with canvas (requires extra components, using placeholder)
    st.info("Interactive Canvas coming soon! Use the Quick Add feature below.")
    
    if st.session_state.rooms:
        st.write("### Your Floor Plan")
        # For prototype, drawing a simple box layout on a grid
        # In a real app, use pydeck or matplotlib for this
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.set_facecolor('#0f172a')
        fig.patch.set_facecolor('#0f172a')
        
        curr_x = 0
        for room in st.session_state.rooms:
            rect = plt.Rectangle((curr_x, 0), room.length_ft, room.width_ft, fill=True, color='#7B2FF7', alpha=0.3, edgecolor='#00D2FF', linewidth=2)
            ax.add_patch(rect)
            ax.text(curr_x + room.length_ft/2, room.width_ft/2, room.name, color='white', ha='center', va='center')
            curr_x += room.length_ft + 2
            
        ax.set_xlim(0, curr_x + 5)
        ax.set_ylim(0, 50)
        ax.set_aspect('equal')
        plt.axis('off')
        st.pyplot(fig)
    else:
        st.warning("Add some rooms in the Scanner tab first!")

def show_house_mapper():
    st.title("🗺️ House Mapper")
    st.write("Generate a house layout based on land size.")
    
    land_l = st.number_input("Land Length (ft)", min_value=20.0, value=50.0)
    land_w = st.number_input("Land Width (ft)", min_value=20.0, value=30.0)
    
    if st.button("Generate AI Layout"):
        with st.spinner("AI is calculating optimal layout..."):
            import time
            time.sleep(1.5)
            
            layout_rooms = ai_engine.generate_layout_logic(land_l, land_w)
            st.success(f"AI Layout Generated for {land_l*land_w:.0f} sq ft!")
            
            st.markdown(f"### AI-Optimized Floor Plan")
            for r in layout_rooms:
                st.write(f"- **{r['label']}**: {r['size']:.1f} sq ft")
            
            st.info("Efficiency Score: 94% | Daylight Level: Excellent")
            
            # Simple SVG or Plotly visualization here
            st.write("Visualizing 2D Map...")
            st.image("https://images.unsplash.com/photo-1574362848149-11496d93a7c7?auto=format&fit=crop&w=800&q=80", width=400)

if __name__ == "__main__":
    main()
