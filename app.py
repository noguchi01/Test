import streamlit as st

# --- データベース（テンプレート）の設定 ---
ACADEMIC_DB = {
    "教育学": {
        "keywords": ["隠れたカリキュラム", "教育格差", "学習意欲の動機付け", "非認知能力"],
        "dilemma": "「個性を伸ばす教育」と「社会で必要な共通スキルの習得（標準化）」のバランスをどう取るか？",
        "vision": "教育制度や心理的側面から、現象を客観的に分析する視点が必要です。"
    },
    "経済学": {
        "keywords": ["市場の失敗", "インセンティブ設計", "再分配政策", "行動経済学"],
        "dilemma": "「経済効率性（成長）」を追求することで生じる「不平等（格差）」を、政策的にどう是正すべきか？",
        "vision": "感情的な不満を、資源配分や数値的なメカニズムの問題として捉え直しましょう。"
    },
    "経営学": {
        "keywords": ["コーポレート・ガバナンス", "人的資源管理（HRM）", "CSV（共通価値の創造）", "組織文化"],
        "dilemma": "「短期的な利益追求」と「従業員の幸福や環境保護（長期的な持続性）」をどう両立させるか？",
        "vision": "特定の企業への好悪を、組織の持続可能性や競争戦略の理論に昇華させます。"
    },
    "法学": {
        "keywords": ["適正手続き（デュー・プロセス）", "罪刑法定主義", "公共の福祉", "リーガル・マインド"],
        "dilemma": "「個人の自由・権利」の守護と、「社会全体の秩序・安全」の維持が衝突した際、法はどうあるべきか？",
        "vision": "「許せない」という正義感を、既存の法体系や基本的人権の観点から論理的に再構築します。"
    },
    "国際関係学": {
        "keywords": ["安全保障のジレンマ", "ソフト・パワー", "リアリズム vs リベラリズム", "国際公序"],
        "dilemma": "「自国の利益（国家主権）」と「国際社会全体の利益（地球規模課題の解決）」の対立をどう乗り越えるか？",
        "vision": "平和への願いを、国家間のパワーバランスや国際協力のメカニズムとして客観視します。"
    }
}

# --- UIの設定 ---
st.set_page_config(page_title="志望理由・昇華アシスタント", layout="centered")

st.title("🎓 学術的問いへの昇華アプリ")
st.write("あなたの「素朴な思い」を、大学での「学術的な問い」に変換します。")

# STEP 1: 感情の入力
st.header("Step 1: あなたの今の思い")
user_emotion = st.text_area("例：SNSの誹謗中傷をなくしたい、不登校の子を助けたい、など", height=100)

# STEP 2: 分野の選択
st.header("Step 2: どの学問の視点で考えたい？")
selected_domain = st.selectbox("分野を選択してください", list(ACADEMIC_DB.keys()))

# STEP 3: 変換実行
if st.button("学術的視点に変換する"):
    if user_emotion:
        data = ACADEMIC_DB[selected_domain]
        
        st.divider()
        st.subheader(f"🔍 {selected_domain}的なアプローチ")
        
        # 概念への翻訳
        st.markdown(f"**【学術キーワード】**")
        st.info("・" + "  ・".join(data["keywords"]))
        
        # 二律背反の提示
        st.markdown(f"**【深めるための問い（葛藤）】**")
        st.warning(data["dilemma"])
        
        # アドバイス
        st.markdown(f"**【指導のアドバイス】**")
        st.success(f"「{user_emotion}」という思いを、{data['vision']}")
        
        # 志望理由書の書き出し例
        st.markdown("---")
        st.markdown("**【志望理由書の書き出しヒント】**")
        st.code(f"私は〇〇という経験から「{user_emotion}」という課題意識を持った。本学では、単なる対策に留まらず、{data['keywords'][0]}の観点から、{data['dilemma'][:20]}...といった構造的課題を研究したい。")
    else:
        st.error("まずはあなたの思いを入力してください。")
