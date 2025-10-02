import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import io
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(
    layout="wide", 
    page_title="Student Performance Analytics", 
    page_icon="📊",
    initial_sidebar_state="expanded"
)

# Simplified and fixed CSS styles
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        
        /* Global Styles */
        * {
            font-family: 'Inter', sans-serif;
        }
        
        .stApp {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }
        
        /* Main content area */
        .main .block-container {
            padding-top: 2rem !important;
            padding-bottom: 2rem !important;
            background: rgba(255, 255, 255, 0.98) !important;
            border-radius: 20px;
            margin: 1rem;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
        }
        
        /* Fix header text visibility */
        .main h1 {
            color: #2c3e50 !important;
            text-align: center;
            font-weight: 700 !important;
            font-size: 2.5rem !important;
            margin-bottom: 1rem !important;
        }

        .main h2 {
            color: #2c3e50 !important;
            font-weight: 600 !important;
            font-size: 1.8rem !important;
            margin-top: 2rem !important;
            border-bottom: 3px solid #667eea;
            padding-bottom: 0.5rem;
            display: inline-block;
        }

        .main h3 {
            color: #34495e !important;
            font-weight: 600 !important;
            font-size: 1.4rem !important;
        }
        
        /* Fix paragraph text */
        .main p {
            color: #2c3e50 !important;
        }
        
        /* Sidebar styling */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #f8f9ff 0%, #e8ecff 100%) !important;
            border-right: 3px solid #667eea;
        }
        
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3,
        section[data-testid="stSidebar"] h4 {
            color: #667eea !important;
        }
        
        section[data-testid="stSidebar"] p,
        section[data-testid="stSidebar"] label {
            color: #2c3e50 !important;
        }
        
        /* Dataframe styling */
        .stDataFrame {
            border-radius: 15px;
            overflow: hidden;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
        }
        
        /* Tabs styling */
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
        }
        
        .stTabs [data-baseweb="tab"] {
            background: linear-gradient(135deg, #f8f9ff 0%, #e8ecff 100%);
            padding: 1rem 1.5rem;
            border-radius: 15px 15px 0 0;
            font-weight: 600;
            color: #667eea;
            border: 2px solid #e1e8ff;
        }

        .stTabs [aria-selected="true"] {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
            color: white !important;
            border-color: #667eea !important;
        }
        
        /* Metrics styling */
        [data-testid="metric-container"] {
            background: linear-gradient(135deg, #f8f9ff 0%, #e8ecff 100%);
            border: 2px solid #e1e8ff;
            border-radius: 15px;
            padding: 1.5rem;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
        }
        
        [data-testid="metric-container"] label {
            color: #667eea !important;
            font-weight: 600 !important;
        }
        
        [data-testid="metric-container"] [data-testid="stMetricValue"] {
            color: #2c3e50 !important;
        }
        
        /* Button styling */
        .stButton > button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white !important;
            border: none;
            border-radius: 10px;
            padding: 0.75rem 2rem;
            font-weight: 600;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        }
        
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
        }
        
        /* Alert/info boxes */
        .stAlert {
            border-radius: 15px;
            border-left: 5px solid #667eea;
        }
        
        /* Plotly charts container */
        .js-plotly-plot {
            border-radius: 15px;
            overflow: hidden;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
        }
        
        /* Custom classes */
        .insight-box {
            background: linear-gradient(135deg, #f8f9ff 0%, #e8ecff 100%);
            border-left: 5px solid #667eea;
            padding: 1.5rem;
            border-radius: 10px;
            margin: 1rem 0;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
        }
        
        .insight-box h4 {
            color: #667eea !important;
            font-weight: 600;
            margin-bottom: 0.5rem;
        }
        
        .insight-box p, .insight-box li {
            color: #2c3e50 !important;
        }
        
        .stat-card {
            background: white;
            padding: 1.5rem;
            border-radius: 15px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
            border-left: 5px solid #667eea;
            margin: 1rem 0;
        }
        
        .stat-card h4 {
            color: #667eea !important;
            margin-bottom: 0.5rem;
        }
        
        .stat-card p, .stat-card strong {
            color: #000000 !important;
        }
    </style>
""", unsafe_allow_html=True)

# Header with inline styling for better visibility
st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem; padding: 1rem;">
        <h1 style="color: #2c3e50 !important; margin-bottom: 0.5rem;">📊 Student Exam Performance Analytics Dashboard</h1>
        <p style="font-size: 1.2rem; color: #555 !important; font-weight: 500; margin: 0;">
            Comprehensive exploratory data analysis of student academic performance
        </p>
    </div>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    try:
        df = pd.read_csv('student-mat.csv', sep=';')
        # Ensure proper data types to avoid JSON serialization issues
        for col in df.columns:
            if df[col].dtype == 'object':
                df[col] = df[col].astype(str)
        return df
    except FileNotFoundError:
        st.error("📁 Dataset file 'student-mat.csv' not found. Please upload the file to continue.")
        return None

df = load_data()

if df is not None:
    # Enhanced sidebar
    with st.sidebar:
        st.markdown("""
            <div style="text-align: center; padding: 1rem; background: white; border-radius: 15px; margin-bottom: 2rem; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
                <h2 style="margin: 0; color: #000000;">🎛️ Dashboard Controls</h2>
            </div>
                     <style>
    [data-testid="stMetricValue"] {
        color: black !important;   /* makes metric number black */
    }
    
    </style>
        """, unsafe_allow_html=True)

        # Dataset overview
        st.markdown("""
            <div class="stat-card">
                <h4>📊 Dataset Overview</h4>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Total Students", len(df))
        with col2:
            st.metric("Features", len(df.columns))
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Filters
        st.markdown("### 🔍 Filter Options")
        gender_filter = st.multiselect(
            "Select Gender", 
            options=df['sex'].unique(), 
            default=df['sex'].unique(),
            help="Filter students by gender"
        )
        
        parent_edu_filter = st.multiselect(
            "Select Parental Status", 
            options=df['Pstatus'].unique(),
            default=df['Pstatus'].unique(),
            help="Filter by parental cohabitation status"
        )
        
        # Filter data
        filtered_df = df[(df['sex'].isin(gender_filter)) & (df['Pstatus'].isin(parent_edu_filter))]
        
        st.markdown(f"""
            <div class="stat-card">
                <h4>📈 Filtered Results</h4>
                <p><strong>{len(filtered_df)}</strong> students match your criteria</p>
                <p><strong>{len(filtered_df)/len(df)*100:.1f}%</strong> of total dataset</p>
            </div>
        """, unsafe_allow_html=True)

    # Main dashboard tabs
    tab1, tab2, tab3, tab4 = st.tabs(["🔍 Dataset Overview", "📊 Statistical Analysis", "📈 Visualizations", "💡 Key Insights"])

    with tab1:
        st.markdown("## 🔍 Dataset Preview & Information")
        
        # Quick stats
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Average Final Grade", f"{filtered_df['G3'].mean():.2f}")
        with col2:
            st.metric("Male Students", len(filtered_df[filtered_df['sex'] == 'M']))
        with col3:
            st.metric("Female Students", len(filtered_df[filtered_df['sex'] == 'F']))
        with col4:
            st.metric("Pass Rate (G3≥10)", f"{len(filtered_df[filtered_df['G3']>=10])/len(filtered_df)*100:.1f}%")
        
        st.markdown("### 📋  Student Dataset")
        st.dataframe(filtered_df.head(10))

        st.markdown("### ℹ️ Dataset Information")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            buffer = io.StringIO()
            filtered_df.info(buf=buffer)
            info_str = buffer.getvalue()
            st.text_area("Dataset Info", info_str, height=300)
        
        with col2:
            st.markdown("#### 📊 Data Types")
            dtype_counts = filtered_df.dtypes.value_counts()
            dtype_names = [str(dtype) for dtype in dtype_counts.index]
            fig_dtype = px.pie(
                values=dtype_counts.values.tolist(), 
                names=dtype_names,
                color_discrete_sequence=px.colors.sequential.Purples
            )
            fig_dtype.update_layout(
                title="Distribution of Data Types",
                height=300
            )
            st.plotly_chart(
                fig_dtype,
                config={}
            )


        # Missing values analysis
        st.markdown("### 🔍 Data Quality Check")
        missing_values = filtered_df.isnull().sum()
        if missing_values.sum() == 0:
            st.success("✅ No missing values found in the dataset!")
        else:
            st.write("Missing values by column:")
            st.write(missing_values[missing_values > 0])

    with tab2:
        st.markdown("## 📊 Statistical Analysis")
        
        # Summary statistics
        st.markdown("### 📈 Descriptive Statistics")
        st.dataframe(filtered_df.describe().round(2))

        # Correlation heatmap
        st.markdown("### 🔥 Correlation Analysis")
        numeric_df = filtered_df.select_dtypes(include=['number'])
        corr = numeric_df.corr()

        fig_heatmap = go.Figure(data=go.Heatmap(
            z=corr.values.tolist(),
            x=corr.columns.tolist(),
            y=corr.columns.tolist(),
            colorscale='RdBu',
            zmid=0,
            text=corr.round(2).values.tolist(),
            texttemplate="%{text}",
            textfont={"size":10},
            hoverongaps=False
        ))
        
        fig_heatmap.update_layout(
            title="Interactive Correlation Heatmap",
            height=600
        )
        
        st.plotly_chart(
            fig_heatmap,
            config={}
        )

    with tab3:
        st.markdown("## 📈 Data Visualizations")

        # Boxplots
        st.markdown("### 📦 Distribution Analysis")
        numeric_cols = filtered_df.select_dtypes(include=['number']).columns.tolist()
        
        fig_box = make_subplots(
            rows=2, cols=4,
            subplot_titles=numeric_cols[:8],
            vertical_spacing=0.15,
            horizontal_spacing=0.1
        )
        
        for i, col in enumerate(numeric_cols[:8]):
            row = i // 4 + 1
            col_pos = i % 4 + 1
            col_data = filtered_df[col].dropna().tolist()
            fig_box.add_trace(
                go.Box(y=col_data, name=col, showlegend=False, marker_color='#667eea'),
                row=row, col=col_pos
            )
        
        fig_box.update_layout(height=600, title_text="Distribution of Numeric Features")
        st.plotly_chart(
            fig_box,
            config={}
        )

        # Performance Analysis
        st.markdown("### 📊 Performance Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            avg_grade = filtered_df.groupby('Pstatus')['G3'].mean().reset_index()
            fig_bar1 = px.bar(
                avg_grade, x='Pstatus', y='G3',
                labels={'G3': 'Average Final Grade', 'Pstatus': 'Parental Status'},
                title="Final Grade by Parental Status",
                color='G3',
                color_continuous_scale='Viridis'
            )
            fig_bar1.update_layout(height=400)
            st.plotly_chart(fig_bar1, config={})
        
        with col2:
            avg_school = filtered_df.groupby('school')['G3'].mean().reset_index()
            fig_bar2 = px.bar(
                avg_school, x='school', y='G3',
                labels={'G3': 'Average Final Grade', 'school': 'School'},
                title="Final Grade by School",
                color='G3',
                color_continuous_scale='Plasma'
            )
            fig_bar2.update_layout(height=400)
            st.plotly_chart(fig_bar2, config={})

        # Internet access analysis
        st.markdown("### 🌐 Technology Impact Analysis")
        avg_internet = filtered_df.groupby('internet')['G3'].mean().reset_index()
        fig_internet = px.bar(
            avg_internet, x='internet', y='G3',
            labels={'G3': 'Average Final Grade', 'internet': 'Internet Access'},
            title="Impact of Internet Access on Academic Performance",
            color='G3',
            color_continuous_scale='Blues',
            text='G3'
        )
        fig_internet.update_traces(texttemplate='%{text:.1f}', textposition='outside')
        fig_internet.update_layout(height=400)
        st.plotly_chart(fig_internet,  config={})

        # Scatter matrix
        st.markdown("### 🎯 Relationship Analysis")
        
        fig_grades = px.scatter_matrix(
            filtered_df, 
            dimensions=['G1', 'G2', 'G3', 'studytime'],
            color='sex',
            title="Grade Progression and Study Time Analysis",
            height=600,
            color_discrete_map={'M': '#667eea', 'F': '#764ba2'}
        )
        fig_grades.update_traces(diagonal_visible=False)
        st.plotly_chart(fig_grades, config={})

        st.markdown("### 🔬 Advanced Behavioral Analysis")
        fig_extended = px.scatter_matrix(
            filtered_df, 
            dimensions=['G3', 'absences', 'failures', 'Dalc', 'Walc'],
            color='sex',
            title="Academic Performance vs Risk Factors",
            height=700,
            color_discrete_map={'M': '#667eea', 'F': '#764ba2'}
        )
        fig_extended.update_traces(diagonal_visible=False)
        st.plotly_chart(fig_extended, config={})

    with tab4:
        st.markdown("## 💡 Key Insights & Analysis")

        # Top correlations
        st.markdown("### 🎯 Performance Predictors")
        corr_matrix = filtered_df.select_dtypes(include=['number']).corr()
        corr_final = corr_matrix[['G1', 'G2', 'G3']].abs().sort_values(by='G3', ascending=False)
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.dataframe(corr_final.round(3))
        
        with col2:
            corr_with_g3 = corr_matrix['G3'].abs().sort_values(ascending=False)[1:6]
            fig_corr = px.bar(
                x=corr_with_g3.values.tolist(), 
                y=corr_with_g3.index.tolist(),
                orientation='h',
                title="Top 5 Correlations with G3",
                color=corr_with_g3.values.tolist(),
                color_continuous_scale='Purples'
            )
            st.plotly_chart(fig_corr, config={})

        st.markdown("""
            <div class="insight-box">
                <h4>🔍 Key Finding</h4>
                <p>The strongest predictors of final exam performance (G3) are <strong>G1</strong> and <strong>G2</strong> (previous period grades). 
                This suggests that consistent academic performance is the best indicator of future success.</p>
            </div>
        """, unsafe_allow_html=True)

        # Study time analysis
        st.markdown("### 📚 Study Habits Impact")
        
        col1, col2 = st.columns(2)
        
        with col1:
            studytime_corr = filtered_df[['studytime', 'G1', 'G2', 'G3']].corr()['studytime']
            st.write("**Study Time Correlations:**")
            st.dataframe(studytime_corr.round(3))
        
        with col2:
            avg_studytime = filtered_df.groupby('studytime')['G3'].mean().reset_index()
            avg_studytime['studytime'] = avg_studytime['studytime'].astype(str)
            avg_studytime['G3'] = avg_studytime['G3'].round(2)
            fig_study = px.line(
                avg_studytime, x='studytime', y='G3',
                title="Grade Performance by Study Time",
                markers=True,
                color_discrete_sequence=['#667eea']
            )
            st.plotly_chart(fig_study, config={})

        st.markdown("""
            <div class="insight-box">
                <h4>📖 Study Time Insight</h4>
                <p>Study time shows a <strong>positive correlation</strong> with all exam grades. However, the relationship isn't perfectly linear, 
                suggesting that study quality and individual learning efficiency matter as much as quantity.</p>
            </div>
        """, unsafe_allow_html=True)

        # Gender analysis
        st.markdown("### 👥 Gender Performance Analysis")
        
        fig_gender = px.violin(
            filtered_df, x='sex', y='G3', 
            title="Grade Distribution by Gender",
            box=True,
            color='sex',
            color_discrete_map={'M': '#667eea', 'F': '#764ba2'}
        )
        st.plotly_chart(fig_gender,  config={})

        col1, col2 = st.columns(2)
        with col1:
            avg_g3_gender = filtered_df.groupby('sex')['G3'].agg(['mean', 'median', 'std']).round(2)
            st.write("**Performance Statistics by Gender:**")
            st.dataframe(avg_g3_gender)
        
        with col2:
            pass_rate_gender = filtered_df[filtered_df['G3'] >= 10].groupby('sex').size() / filtered_df.groupby('sex').size() * 100
            st.write("**Pass Rate by Gender (G3 ≥ 10):**")
            for gender, rate in pass_rate_gender.items():
                st.metric(f"{gender}", f"{rate:.1f}%")

        st.markdown("""
            <div class="insight-box">
                <h4>⚖️ Gender Analysis</h4>
                <p>Both genders show <strong>similar performance distributions</strong> with overlapping ranges. 
                Any differences are minimal compared to other factors like previous grades, study habits, or family support.</p>
            </div>
        """, unsafe_allow_html=True)


else:
    st.error("Unable to load the dataset. Please check if 'student-mat.csv' is available in the current directory.")