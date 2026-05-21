
import streamlit as st

st.set_page_config(
    page_title="Research Statistics Assistant Plus",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Research Statistics Assistant Plus")
st.caption("Başlangıç seviyesinden akademik makale düzeyine kadar istatistik test seçimi, örnek veri yapıları ve sonuç yazımı rehberi.")

st.info(
    "Bu uygulama istatistiksel test seçimine yardımcı olur. Nihai analiz öncesinde veri yapısı, örneklem büyüklüğü, varsayımlar ve danışman/istatistik uzmanı görüşü dikkate alınmalıdır."
)

# -----------------------------
# Data dictionaries
# -----------------------------

DATA_TYPE_EXAMPLES = {
    "Sürekli / Ölçümsel veri": {
        "explanation": "Sayısal ölçüm verisidir. Ortalama, standart sapma, medyan gibi değerlerle özetlenir.",
        "examples": [
            "Yaş",
            "NPC çapı (mm)",
            "IOF horizontal çapı (mm)",
            "FPM anteroposterior çapı (mm)",
            "HU değeri",
            "Tedavi süresi",
            "Anksiyete skoru toplam puanı"
        ],
        "table": [
            ["Hasta ID", "Grup", "Yaş", "NPC çapı (mm)", "IOF horizontal (mm)"],
            ["1", "Normal", "24", "4.8", "3.2"],
            ["2", "Genişlemiş", "31", "7.1", "3.8"],
            ["3", "Kist", "42", "12.4", "4.5"],
        ]
    },
    "Kategorik veri": {
        "explanation": "Sınıf veya grup bildiren veridir. Sayı ve yüzde ile özetlenir.",
        "examples": [
            "Cinsiyet: kadın/erkek",
            "Lezyon varlığı: var/yok",
            "NPC şekli: round/oval/heart-shaped",
            "Endikasyon: gömülü diş, travma, kleft, patoloji",
            "Tanı: doğru/yanlış",
            "Model cevabı: değişti/değişmedi"
        ],
        "table": [
            ["Hasta ID", "Cinsiyet", "NPC aksiyal şekil", "Patoloji var mı?"],
            ["1", "Kadın", "Round", "Yok"],
            ["2", "Erkek", "Oval", "Var"],
            ["3", "Kadın", "Heart-shaped", "Yok"],
        ]
    },
    "Ordinal veri": {
        "explanation": "Sıralı kategorik veridir. Kategoriler arasında sıra vardır ama aralıkların eşit olduğu garanti değildir.",
        "examples": [
            "Likert 1-5 ölçeği",
            "Ağrı: hafif/orta/şiddetli",
            "Memnuniyet düzeyi",
            "Radyolojik kalite skoru: düşük/orta/yüksek",
            "Güven düzeyi: düşük/orta/yüksek"
        ],
        "table": [
            ["Katılımcı", "Memnuniyet (1-5)", "Anksiyete düzeyi", "Güven"],
            ["1", "2", "Yüksek", "Düşük"],
            ["2", "4", "Orta", "Orta"],
            ["3", "5", "Düşük", "Yüksek"],
        ]
    },
    "Binary veri": {
        "explanation": "İki olası sonucu olan kategorik veridir.",
        "examples": [
            "Hastalık var/yok",
            "Tanı doğru/yanlış",
            "Lezyon pozitif/negatif",
            "Başarı var/yok",
            "Komplikasyon gelişti/gelişmedi"
        ],
        "table": [
            ["Hasta ID", "Diabetes Mellitus", "OMS var mı?", "Model doğru mu?"],
            ["1", "Var", "Var", "Evet"],
            ["2", "Yok", "Yok", "Hayır"],
            ["3", "Var", "Yok", "Evet"],
        ]
    },
}

TEST_LIBRARY = {
    "Independent t-test": {
        "use": "İki bağımsız grubun sürekli bir ölçüm ortalamasını karşılaştırmak için kullanılır.",
        "example": "Kadın ve erkek hastaların NPC çap ortalamaları farklı mı?",
        "data": "Sonuç değişkeni sürekli olmalı; gruplar iki ve bağımsız olmalı.",
        "assumptions": "Yaklaşık normal dağılım, bağımsız gözlemler, tercihen varyans homojenliği.",
        "spss": "Analyze → Compare Means → Independent-Samples T Test",
        "apa": "Independent samples t-test showed a statistically significant difference between groups (t(df)=..., p=...).",
        "effect": "Cohen's d"
    },
    "Mann–Whitney U": {
        "use": "İki bağımsız grubun sürekli/ordinal verisini normal dağılım yoksa karşılaştırmak için kullanılır.",
        "example": "Kadın ve erkek hastaların yaş dağılımları farklı mı?",
        "data": "Sonuç değişkeni sürekli veya ordinal; iki bağımsız grup.",
        "assumptions": "Bağımsız gözlemler; normal dağılım şart değildir.",
        "spss": "Analyze → Nonparametric Tests → Legacy Dialogs → 2 Independent Samples",
        "apa": "Mann–Whitney U test revealed a statistically significant difference between groups (U=..., p=...).",
        "effect": "r veya rank-biserial correlation"
    },
    "Paired t-test": {
        "use": "Aynı bireylerden alınan iki sürekli ölçümün ortalamasını karşılaştırmak için kullanılır.",
        "example": "Tedavi öncesi ve sonrası ölçüm değişti mi?",
        "data": "Aynı bireyde iki ölçüm; sürekli veri.",
        "assumptions": "Fark değerleri yaklaşık normal dağılmalı.",
        "spss": "Analyze → Compare Means → Paired-Samples T Test",
        "apa": "Paired samples t-test showed a significant difference between measurements (t(df)=..., p=...).",
        "effect": "Cohen's dz"
    },
    "Wilcoxon Signed-Rank": {
        "use": "Aynı bireylerde iki ölçüm var ve normal dağılım yoksa kullanılır.",
        "example": "Aynı hastaların işlem öncesi ve sonrası ağrı skorları farklı mı?",
        "data": "Bağımlı iki ölçüm; sürekli veya ordinal veri.",
        "assumptions": "Eşleştirilmiş veri; normal dağılım gerekmez.",
        "spss": "Analyze → Nonparametric Tests → Legacy Dialogs → 2 Related Samples",
        "apa": "Wilcoxon signed-rank test showed a statistically significant difference (Z=..., p=...).",
        "effect": "r"
    },
    "One-Way ANOVA": {
        "use": "Üç veya daha fazla bağımsız grubun sürekli değişken ortalamalarını karşılaştırmak için kullanılır.",
        "example": "Normal, genişlemiş, patoloji şüphesi ve kist gruplarında IOF ölçümleri farklı mı?",
        "data": "Sürekli sonuç değişkeni; 3+ bağımsız grup.",
        "assumptions": "Normal dağılım, bağımsızlık, varyans homojenliği.",
        "spss": "Analyze → Compare Means → One-Way ANOVA",
        "apa": "One-way ANOVA revealed a statistically significant difference among groups (F(df1,df2)=..., p=...).",
        "effect": "Eta squared veya partial eta squared"
    },
    "Kruskal–Wallis": {
        "use": "Üç veya daha fazla bağımsız grubun sürekli/ordinal verisini normal dağılım yoksa karşılaştırmak için kullanılır.",
        "example": "CBCT endikasyon gruplarında yaş dağılımı farklı mı?",
        "data": "Sürekli veya ordinal sonuç; 3+ bağımsız grup.",
        "assumptions": "Bağımsız gözlemler; normal dağılım şart değildir.",
        "spss": "Analyze → Nonparametric Tests → Legacy Dialogs → K Independent Samples",
        "apa": "Kruskal–Wallis test showed a statistically significant difference among groups (H=..., p=...).",
        "effect": "Epsilon squared veya eta squared based on H"
    },
    "Repeated Measures ANOVA": {
        "use": "Aynı bireylerden alınan üç veya daha fazla sürekli ölçümü karşılaştırmak için kullanılır.",
        "example": "Aynı hastaların 1., 2. ve 3. zaman noktasındaki skorları değişiyor mu?",
        "data": "Aynı bireylerde 3+ sürekli ölçüm.",
        "assumptions": "Normal dağılım ve sphericity varsayımı.",
        "spss": "Analyze → General Linear Model → Repeated Measures",
        "apa": "Repeated measures ANOVA indicated a significant time effect (F=..., p=...).",
        "effect": "Partial eta squared"
    },
    "Friedman": {
        "use": "Aynı bireylerde 3+ ölçüm var ve normal dağılım yoksa kullanılır.",
        "example": "Aynı değerlendiricinin üç farklı zamanda verdiği ordinal skorlar farklı mı?",
        "data": "Bağımlı 3+ ölçüm; sürekli/ordinal veri.",
        "assumptions": "Eşleştirilmiş ölçümler; normal dağılım gerekmez.",
        "spss": "Analyze → Nonparametric Tests → Legacy Dialogs → K Related Samples",
        "apa": "Friedman test showed a statistically significant difference across time points (χ²=..., p=...).",
        "effect": "Kendall's W"
    },
    "Chi-Square": {
        "use": "İki kategorik değişken arasında ilişki olup olmadığını değerlendirmek için kullanılır.",
        "example": "Cinsiyet ile CBCT endikasyonu arasında ilişki var mı?",
        "data": "İki kategorik değişken.",
        "assumptions": "Beklenen hücre sayılarının çoğu 5 ve üzerinde olmalı.",
        "spss": "Analyze → Descriptive Statistics → Crosstabs → Statistics → Chi-square",
        "apa": "Chi-square test showed a statistically significant association between variables (χ²(df)=..., p=...).",
        "effect": "Cramer's V"
    },
    "Fisher Exact": {
        "use": "Kategorik veride hücre sayıları küçükse Chi-square yerine kullanılır.",
        "example": "Nadir görülen bir bulgunun iki grup arasındaki dağılımı farklı mı?",
        "data": "İki kategorik değişken; küçük örneklem veya düşük beklenen hücre sayısı.",
        "assumptions": "Küçük örneklem durumuna uygundur.",
        "spss": "Analyze → Descriptive Statistics → Crosstabs → Exact",
        "apa": "Fisher's exact test indicated a statistically significant association (p=...).",
        "effect": "Odds ratio veya phi"
    },
    "Pearson Correlation": {
        "use": "İki sürekli ve normal dağılan değişken arasındaki doğrusal ilişkiyi inceler.",
        "example": "NPC çapı ile IOF horizontal ölçümü ilişkili mi?",
        "data": "İki sürekli değişken.",
        "assumptions": "Normal dağılım, doğrusal ilişki, uç değerlerin kontrolü.",
        "spss": "Analyze → Correlate → Bivariate → Pearson",
        "apa": "Pearson correlation showed a significant relationship between variables (r=..., p=...).",
        "effect": "r"
    },
    "Spearman Correlation": {
        "use": "Normal dağılmayan sürekli verilerde veya ordinal verilerde ilişkiyi inceler.",
        "example": "Likert güven skoru ile başarı skoru ilişkili mi?",
        "data": "Ordinal veya normal dağılmayan sürekli veri.",
        "assumptions": "Monotonik ilişki; normal dağılım gerekmez.",
        "spss": "Analyze → Correlate → Bivariate → Spearman",
        "apa": "Spearman correlation showed a significant association (rho=..., p=...).",
        "effect": "rho"
    },
    "Linear Regression": {
        "use": "Sürekli bir sonuç değişkenini bir veya daha fazla değişkenle açıklamak için kullanılır.",
        "example": "Yaş, cinsiyet ve NPC çapı IOF ölçümünü etkiliyor mu?",
        "data": "Sonuç değişkeni sürekli olmalı.",
        "assumptions": "Doğrusallık, normal artıklar, homoskedastisite, bağımsızlık, multicollinearity kontrolü.",
        "spss": "Analyze → Regression → Linear",
        "apa": "Linear regression analysis showed that ... significantly predicted ... (β=..., p=...).",
        "effect": "R², adjusted R², standardized beta"
    },
    "Logistic Regression": {
        "use": "Binary bir sonucu etkileyen faktörleri incelemek için kullanılır.",
        "example": "Diabetes mellitus OMS varlığını artırıyor mu?",
        "data": "Sonuç değişkeni var/yok, doğru/yanlış gibi binary olmalı.",
        "assumptions": "Bağımsız gözlemler; yeterli olay sayısı; multicollinearity kontrolü.",
        "spss": "Analyze → Regression → Binary Logistic",
        "apa": "Logistic regression showed that ... was significantly associated with ... (OR=..., 95% CI=..., p=...).",
        "effect": "Odds ratio"
    },
    "ROC Analysis": {
        "use": "Bir testin/tahmin skorunun hasta-sağlıklı veya pozitif-negatif ayrım gücünü değerlendirir.",
        "example": "Bir ölçüm değeri patolojiyi ayırt edebiliyor mu?",
        "data": "Bir sürekli test skoru ve gerçek durum değişkeni gerekir.",
        "assumptions": "Gerçek pozitif/negatif sınıflama güvenilir olmalı.",
        "spss": "Analyze → Classify → ROC Curve",
        "apa": "ROC analysis demonstrated an AUC of ... (95% CI: ...), indicating ... diagnostic performance.",
        "effect": "AUC"
    },
    "Cohen's Kappa": {
        "use": "Kategorik değerlendirmelerde gözlemci içi veya gözlemciler arası uyumu ölçer.",
        "example": "Aynı radyoloğun NPC şekil sınıflaması iki okumada uyumlu mu?",
        "data": "Kategorik sınıflama verisi.",
        "assumptions": "Aynı kategorilerle tekrarlı değerlendirme.",
        "spss": "Analyze → Descriptive Statistics → Crosstabs → Statistics → Kappa",
        "apa": "Intra-observer agreement was ... according to Cohen's kappa (κ=...).",
        "effect": "Kappa"
    },
    "ICC": {
        "use": "Sürekli ölçümlerde gözlemci içi veya gözlemciler arası güvenilirliği ölçer.",
        "example": "IOF çap ölçümleri iki okumada tutarlı mı?",
        "data": "Sürekli ölçüm verisi.",
        "assumptions": "Aynı ölçümlerin tekrarlı yapılması.",
        "spss": "Analyze → Scale → Reliability Analysis → Intraclass correlation coefficient",
        "apa": "The intra-observer reliability was excellent (ICC=..., 95% CI: ...).",
        "effect": "ICC"
    },
    "Cronbach Alpha": {
        "use": "Bir ölçeğin iç tutarlılığını değerlendirir.",
        "example": "Anket maddeleri aynı kavramı ölçüyor mu?",
        "data": "Aynı ölçeğe ait çoklu Likert maddeleri.",
        "assumptions": "Maddeler aynı yapıyı ölçmeli.",
        "spss": "Analyze → Scale → Reliability Analysis",
        "apa": "The scale demonstrated acceptable internal consistency (Cronbach's α=...).",
        "effect": "Cronbach's alpha"
    },
    "EFA / Factor Analysis": {
        "use": "Anket maddelerinin hangi alt boyutlarda toplandığını keşfetmek için kullanılır.",
        "example": "Uzmanlık tercihi anketi kaç alt boyuttan oluşuyor?",
        "data": "Çok sayıda Likert tipi madde.",
        "assumptions": "Yeterli örneklem; KMO ve Bartlett testi uygunluğu.",
        "spss": "Analyze → Dimension Reduction → Factor",
        "apa": "Exploratory factor analysis identified ... factors explaining ...% of the variance.",
        "effect": "Factor loadings, explained variance"
    },
}

CBCT_EXAMPLES = [
    {
        "title": "NPC çap grupları ile IOF ölçümü",
        "question": "NPC çap grupları arasında IOF horizontal ölçümü farklı mı?",
        "variables": "Bağımsız değişken: NPC grubu (Normal/Genişlemiş/Patoloji/Kist). Sonuç: IOF horizontal ölçümü (mm).",
        "test": "Normal dağılım varsa One-Way ANOVA; yoksa Kruskal–Wallis.",
        "posthoc": "ANOVA anlamlı ise Tukey veya Games-Howell; Kruskal anlamlı ise Dunn."
    },
    {
        "title": "NPC şekli ile grup ilişkisi",
        "question": "NPC aksiyal şekli ile NPC çap grubu arasında ilişki var mı?",
        "variables": "İki değişken de kategorik.",
        "test": "Chi-square; hücre sayıları düşükse Fisher Exact.",
        "posthoc": "Gerekirse adjusted residual veya ikili oran karşılaştırmaları."
    },
    {
        "title": "İntra-observer reliability",
        "question": "Aynı gözlemcinin iki hafta arayla yaptığı ölçümler uyumlu mu?",
        "variables": "Morfoloji kategorikse Kappa; mm ölçümleri sürekliyse ICC.",
        "test": "Cohen's Kappa ve ICC.",
        "posthoc": "Post-hoc gerekmez."
    },
    {
        "title": "Pediatrik CBCT endikasyonları",
        "question": "Cinsiyet ile CBCT endikasyonu arasında ilişki var mı?",
        "variables": "Cinsiyet kategorik, endikasyon kategorik.",
        "test": "Chi-square.",
        "posthoc": "Hangi hücrelerin fark yarattığını görmek için adjusted residual incelenebilir."
    },
    {
        "title": "Yaş ile endikasyon ilişkisi",
        "question": "Endikasyon gruplarına göre yaş farklı mı?",
        "variables": "Yaş sürekli; endikasyon kategorik ve 3+ grup.",
        "test": "Normal dağılım varsa ANOVA; yoksa Kruskal–Wallis.",
        "posthoc": "Tukey/Games-Howell veya Dunn."
    },
    {
        "title": "Tanısal doğruluk / LLM çalışması",
        "question": "Modelin doğru-yanlış cevabı prompt tipine göre değişiyor mu?",
        "variables": "Doğruluk binary; prompt tipi kategorik.",
        "test": "Chi-square veya logistic regression.",
        "posthoc": "Prompt tipleri arasında ikili karşılaştırmalar için Bonferroni düzeltmesi."
    },
]

EFFECT_GUIDE = [
    ["t-test", "Cohen's d", "0.2 küçük, 0.5 orta, 0.8 büyük"],
    ["ANOVA", "Eta squared", "0.01 küçük, 0.06 orta, 0.14 büyük"],
    ["Chi-square", "Cramer's V", "0.1 küçük, 0.3 orta, 0.5 büyük"],
    ["Korelasyon", "r / rho", "0.1 zayıf, 0.3 orta, 0.5 güçlü"],
    ["Regresyon", "R²", "Modelin sonucu ne kadar açıkladığını gösterir"],
    ["Reliability", "Kappa / ICC", "0.75 üzeri genellikle iyi; 0.90 üzeri mükemmel kabul edilir"],
]

# -----------------------------
# Sidebar beginner glossary
# -----------------------------
with st.sidebar:
    st.header("📌 Mini Sözlük")
    with st.expander("Sürekli veri nedir?"):
        st.write("Ölçülebilen sayısal veridir. Örn: yaş, mm ölçümü, skor, HU değeri.")
    with st.expander("Kategorik veri nedir?"):
        st.write("Sınıf belirten veridir. Örn: kadın/erkek, var/yok, oval/round.")
    with st.expander("Bağımsız grup nedir?"):
        st.write("Farklı kişilerden oluşan gruplardır. Örn: kadınlar ve erkekler.")
    with st.expander("Bağımlı grup nedir?"):
        st.write("Aynı kişiden tekrar ölçüm alınmasıdır. Örn: tedavi öncesi/sonrası.")
    with st.expander("Normal dağılım nedir?"):
        st.write("Verinin çan eğrisi gibi dağılmasıdır. Normal değilse nonparametrik testler tercih edilir.")
    with st.expander("Post-hoc nedir?"):
        st.write("3 veya daha fazla grup arasında genel fark bulunduğunda, farkın hangi gruplar arasında olduğunu gösterir.")

tabs = st.tabs([
    "🧠 Akıllı Test Seçici",
    "📚 Veri Tipi Örnekleri",
    "🧪 Post-Hoc Sihirbazı",
    "📏 Effect Size",
    "💻 SPSS + Sonuç Yazımı",
    "🦷 Dental/CBCT Örnekleri",
    "🔬 Ek Testler",
    "⚠️ Sık Hatalar"
])

# -----------------------------
# Tab 1: Decision engine
# -----------------------------
with tabs[0]:
    st.header("🧠 Akıllı Test Seçici")
    st.write("Seçenekleri doldur. Uygulama sana uygun testi, alternatifini, nedenini ve örnek sonucu gösterecek.")

    col1, col2 = st.columns(2)

    with col1:
        purpose = st.selectbox(
            "1) Ne yapmak istiyorsun?",
            [
                "Grupları karşılaştırmak",
                "İki değişken arasındaki ilişkiye bakmak",
                "Bir sonucu etkileyen faktörleri incelemek",
                "Tanısal performans değerlendirmek",
                "Güvenilirlik / uyum analizi yapmak",
                "Anket / ölçek analizi yapmak"
            ]
        )

        data_type = st.selectbox(
            "2) Ana sonuç verin nasıl?",
            [
                "Sürekli / Ölçümsel veri",
                "Kategorik veri",
                "Ordinal veri",
                "Binary veri",
                "Bilmiyorum"
            ]
        )

        group_count = st.selectbox(
            "3) Kaç grup veya ölçüm var?",
            [
                "2 grup/ölçüm",
                "3 veya daha fazla grup/ölçüm",
                "Grup yok, ilişki/etki bakıyorum"
            ]
        )

    with col2:
        dependency = st.selectbox(
            "4) Gruplar bağımsız mı bağımlı mı?",
            [
                "Bağımsız",
                "Bağımlı / tekrarlı ölçüm",
                "Emin değilim / uygun değil"
            ]
        )

        normality = st.selectbox(
            "5) Sürekli veri normal dağılıyor mu?",
            [
                "Evet",
                "Hayır",
                "Bilmiyorum"
            ]
        )

        expected_cells = st.selectbox(
            "6) Kategorik analizde hücre sayıları yeterli mi?",
            [
                "Evet, çoğu hücrede beklenen sayı ≥5",
                "Hayır, bazı hücrelerde sayı düşük",
                "Kategorik analiz yapmıyorum / bilmiyorum"
            ]
        )

    st.divider()

    if st.button("✅ Bana uygun testi öner", type="primary"):
        recommended = []
        explanation = ""

        if purpose == "Grupları karşılaştırmak":
            if data_type in ["Sürekli / Ölçümsel veri", "Ordinal veri", "Bilmiyorum"]:
                if group_count == "2 grup/ölçüm":
                    if dependency == "Bağımsız":
                        recommended = ["Independent t-test"] if normality == "Evet" else ["Mann–Whitney U"]
                    elif dependency == "Bağımlı / tekrarlı ölçüm":
                        recommended = ["Paired t-test"] if normality == "Evet" else ["Wilcoxon Signed-Rank"]
                    else:
                        recommended = ["Independent t-test", "Paired t-test", "Mann–Whitney U", "Wilcoxon Signed-Rank"]
                elif group_count == "3 veya daha fazla grup/ölçüm":
                    if dependency == "Bağımsız":
                        recommended = ["One-Way ANOVA"] if normality == "Evet" else ["Kruskal–Wallis"]
                    elif dependency == "Bağımlı / tekrarlı ölçüm":
                        recommended = ["Repeated Measures ANOVA"] if normality == "Evet" else ["Friedman"]
                    else:
                        recommended = ["One-Way ANOVA", "Kruskal–Wallis", "Repeated Measures ANOVA", "Friedman"]
            elif data_type in ["Kategorik veri", "Binary veri"]:
                recommended = ["Chi-Square"] if expected_cells.startswith("Evet") else ["Fisher Exact"]

        elif purpose == "İki değişken arasındaki ilişkiye bakmak":
            if data_type == "Sürekli / Ölçümsel veri":
                recommended = ["Pearson Correlation"] if normality == "Evet" else ["Spearman Correlation"]
            elif data_type in ["Ordinal veri", "Bilmiyorum"]:
                recommended = ["Spearman Correlation"]
            else:
                recommended = ["Chi-Square"] if expected_cells.startswith("Evet") else ["Fisher Exact"]

        elif purpose == "Bir sonucu etkileyen faktörleri incelemek":
            if data_type == "Sürekli / Ölçümsel veri":
                recommended = ["Linear Regression"]
            elif data_type in ["Binary veri", "Kategorik veri"]:
                recommended = ["Logistic Regression"]
            else:
                recommended = ["Linear Regression", "Logistic Regression"]

        elif purpose == "Tanısal performans değerlendirmek":
            recommended = ["ROC Analysis"]

        elif purpose == "Güvenilirlik / uyum analizi yapmak":
            if data_type in ["Kategorik veri", "Binary veri", "Ordinal veri"]:
                recommended = ["Cohen's Kappa"]
            elif data_type == "Sürekli / Ölçümsel veri":
                recommended = ["ICC"]
            else:
                recommended = ["Cohen's Kappa", "ICC"]

        elif purpose == "Anket / ölçek analizi yapmak":
            recommended = ["Cronbach Alpha", "EFA / Factor Analysis"]

        if recommended:
            st.subheader("🎯 Önerilen test")
            for test in recommended:
                info = TEST_LIBRARY[test]
                with st.container(border=True):
                    st.markdown(f"### ✅ {test}")
                    st.write(f"**Ne işe yarar?** {info['use']}")
                    st.write(f"**Örnek:** {info['example']}")
                    st.write(f"**Veri yapısı:** {info['data']}")
                    st.write(f"**Dikkat edilmesi gerekenler:** {info['assumptions']}")
                    st.write(f"**Effect size:** {info['effect']}")
                    st.code(info["spss"], language="text")
                    st.success(info["apa"])
        else:
            st.warning("Seçimlere göre net test öneremedim. Veri tipini ve amacını tekrar kontrol et.")

# -----------------------------
# Tab 2: Data examples
# -----------------------------
with tabs[1]:
    st.header("📚 Veri Tipi Örnekleri")
    st.write("Kendi verinin hangi tipe benzediğini buradan kontrol et.")

    selected_type = st.selectbox("Veri tipini seç ve örnekleri gör:", list(DATA_TYPE_EXAMPLES.keys()))
    item = DATA_TYPE_EXAMPLES[selected_type]

    st.subheader(selected_type)
    st.write(item["explanation"])

    col1, col2 = st.columns([1, 1])
    with col1:
        st.markdown("#### Örnek değişkenler")
        for ex in item["examples"]:
            st.write(f"• {ex}")

    with col2:
        st.markdown("#### Örnek veri tablosu")
        st.table(item["table"])

    st.divider()
    st.markdown("### 🧩 Kendi verini sınıflandırmak için hızlı kontrol")
    st.write("Aşağıdaki sorulara göre düşün:")
    st.write("• Değer ölçüm mü? Örn: 4.8 mm, 35 yaş → **sürekli veri**")
    st.write("• Değer sınıf mı? Örn: kadın/erkek, var/yok → **kategorik veri**")
    st.write("• Değer sıralı mı? Örn: düşük/orta/yüksek veya 1–5 Likert → **ordinal veri**")
    st.write("• Sadece iki cevap mı var? Örn: doğru/yanlış → **binary veri**")

# -----------------------------
# Tab 3: Post hoc
# -----------------------------
with tabs[2]:
    st.header("🧪 Post-Hoc Sihirbazı")
    st.write("3 veya daha fazla grup arasında fark bulduysan, farkın hangi gruplar arasında olduğunu post-hoc testlerle anlarsın.")

    main_test = st.selectbox("Hangi ana testten sonra post-hoc arıyorsun?", ["One-Way ANOVA", "Kruskal–Wallis", "Repeated Measures ANOVA", "Friedman"])
    variance = st.selectbox("Varyans homojenliği var mı? (Levene testi)", ["Evet", "Hayır", "Bilmiyorum"])
    comparison_style = st.selectbox("Karşılaştırma tarzın nedir?", ["Tüm grupları birbiriyle karşılaştırmak", "Sadece kontrol grubuyla karşılaştırmak", "Çok sayıda ikili karşılaştırma"])

    if st.button("Post-hoc öner"):
        if main_test == "One-Way ANOVA":
            if variance == "Evet":
                st.success("✅ Tukey post-hoc uygundur.")
                st.write("Tüm grupları birbiriyle karşılaştırmak için sık kullanılır.")
            elif variance == "Hayır":
                st.warning("✅ Games-Howell daha uygundur.")
                st.write("Varyanslar homojen değilse Tukey yerine Games-Howell tercih edilir.")
            else:
                st.info("Önce Levene testi ile varyans homojenliğini kontrol et.")
        elif main_test == "Kruskal–Wallis":
            st.success("✅ Dunn testi önerilir.")
            st.write("Nonparametrik 3+ grup karşılaştırmalarında ikili farkları görmek için kullanılır.")
        elif main_test == "Repeated Measures ANOVA":
            st.success("✅ Bonferroni düzeltmeli pairwise comparisons kullanılabilir.")
        elif main_test == "Friedman":
            st.success("✅ Wilcoxon ikili karşılaştırmaları + Bonferroni düzeltmesi kullanılabilir.")

        if comparison_style == "Sadece kontrol grubuyla karşılaştırmak":
            st.info("Kontrol grubuyla karşılaştırma odaklı çalışmalarda Dunnett testi düşünülebilir.")
        elif comparison_style == "Çok sayıda ikili karşılaştırma":
            st.info("Çok sayıda karşılaştırmada Bonferroni veya Holm düzeltmesi p-hatasını azaltır.")

    st.markdown("""
| Durum | Önerilen post-hoc |
|---|---|
| ANOVA + varyans homojen | Tukey |
| ANOVA + varyans homojen değil | Games-Howell |
| Kontrol grubuyla karşılaştırma | Dunnett |
| Kruskal–Wallis sonrası | Dunn |
| Repeated measures sonrası | Bonferroni düzeltmeli ikili karşılaştırma |
| Friedman sonrası | Wilcoxon + Bonferroni |
""")

# -----------------------------
# Tab 4: Effect size
# -----------------------------
with tabs[3]:
    st.header("📏 Effect Size Rehberi")
    st.write("p değeri farkın var olup olmadığını söyler; effect size farkın/ilişkinin ne kadar güçlü olduğunu gösterir.")
    st.table([["Test", "Effect size", "Basit yorum"]] + EFFECT_GUIDE)

    selected_effect = st.selectbox("Bir effect size seç:", ["Cohen's d", "Eta squared", "Cramer's V", "r / rho", "Odds ratio", "AUC", "ICC / Kappa"])
    if selected_effect == "Cohen's d":
        st.write("İki grup ortalaması arasındaki farkın büyüklüğünü gösterir. 0.2 küçük, 0.5 orta, 0.8 büyük etki olarak yorumlanabilir.")
    elif selected_effect == "Eta squared":
        st.write("ANOVA’da grup değişkeninin sonucu ne kadar açıkladığını gösterir.")
    elif selected_effect == "Cramer's V":
        st.write("İki kategorik değişken arasındaki ilişkinin gücünü gösterir.")
    elif selected_effect == "r / rho":
        st.write("İlişkinin yönünü ve gücünü gösterir. Pozitif değer birlikte artışı, negatif değer biri artarken diğerinin azalışını gösterir.")
    elif selected_effect == "Odds ratio":
        st.write("Bir olayın bir grupta diğerine göre kaç kat daha olası olduğunu gösterir.")
    elif selected_effect == "AUC":
        st.write("Tanısal ayırt etme gücünü gösterir. 0.5 rastgele, 0.7 kabul edilebilir, 0.8 iyi, 0.9 mükemmele yakın kabul edilir.")
    else:
        st.write("Kappa kategorik uyumu, ICC sürekli ölçüm güvenilirliğini gösterir.")

# -----------------------------
# Tab 5: SPSS + APA
# -----------------------------
with tabs[4]:
    st.header("💻 SPSS Menü Yolu + APA/SCI Sonuç Yazımı")

    test_name = st.selectbox("Test seç:", list(TEST_LIBRARY.keys()))
    info = TEST_LIBRARY[test_name]

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("SPSS yolu")
        st.code(info["spss"], language="text")
        st.subheader("Ne işe yarar?")
        st.write(info["use"])

    with col2:
        st.subheader("Sonuç yazım şablonu")
        st.success(info["apa"])
        st.subheader("Effect size")
        st.write(info["effect"])

    st.divider()
    st.markdown("### Türkçe akademik yazım örneği")
    st.write("Değişkenler arasında/ gruplar arasında istatistiksel olarak anlamlı fark/ilişki saptandı (p<0.05).")
    st.write("Anlamlılık bulunmadıysa: Değişkenler arasında istatistiksel olarak anlamlı fark/ilişki saptanmadı (p>0.05).")

# -----------------------------
# Tab 6: Dental/CBCT
# -----------------------------
with tabs[5]:
    st.header("🦷 Dental / CBCT Araştırma Örnekleri")
    st.write("Senin alanına yakın örneklerle hangi verinin hangi teste gittiğini görebilirsin.")

    for ex in CBCT_EXAMPLES:
        with st.container(border=True):
            st.markdown(f"### {ex['title']}")
            st.write(f"**Araştırma sorusu:** {ex['question']}")
            st.write(f"**Değişkenler:** {ex['variables']}")
            st.success(f"**Önerilen test:** {ex['test']}")
            st.info(f"**Ek analiz/post-hoc:** {ex['posthoc']}")

# -----------------------------
# Tab 7: Extra tests
# -----------------------------
with tabs[6]:
    st.header("🔬 Ek Kullanılabilecek Testler ve Ne Zaman Gerekir?")
    st.markdown("""
| Analiz / Test | Ne zaman kullanılır? | Basit örnek |
|---|---|---|
| Shapiro-Wilk | Normal dağılım kontrolü | Yaş normal dağılıyor mu? |
| Kolmogorov-Smirnov | Büyük örneklemde dağılım kontrolü | Ölçüm değerleri normal mi? |
| Levene Test | Varyans homojenliği | ANOVA öncesi grup varyansları eşit mi? |
| Bonferroni | Çoklu karşılaştırma düzeltmesi | Birçok grup ikili karşılaştırılıyor |
| Holm düzeltmesi | Bonferroni’ye göre daha esnek düzeltme | Çoklu p değeri kontrolü |
| McNemar | Bağımlı iki kategorik ölçüm | Aynı model önce/sonra doğru mu? |
| Cochran Q | Bağımlı 3+ binary ölçüm | 3 modelin aynı sorularda doğruluğu farklı mı? |
| Bland–Altman | İki ölçüm yönteminin uyumu | Manuel ölçüm ile yazılım ölçümü uyumlu mu? |
| Kaplan–Meier | Zaman/sağkalım analizi | Başarısızlığa kadar geçen süre |
| Cox Regression | Zaman verisinde risk faktörleri | Komplikasyon riskini etkileyen faktörler |
| PCA | Boyut azaltma | Çok değişkenli ölçümleri azaltma |
| CFA | Önceden bilinen ölçek yapısını doğrulama | Anketin alt boyutları doğrulanıyor mu? |
| Multivariate ANOVA | Birden çok sürekli sonuç birlikte | Birden fazla ölçüm aynı anda karşılaştırılıyor |
| Mixed Models | Eksik/tekrarlı ölçümlü karmaşık veri | Zaman içinde tekrarlayan ölçümler |
""")

    st.warning("Ek testler genellikle daha ileri düzeydedir. Önce araştırma sorusu ve veri yapısı netleştirilmelidir.")

# -----------------------------
# Tab 8: Common mistakes
# -----------------------------
with tabs[7]:
    st.header("⚠️ Sık Yapılan Hatalar")
    st.markdown("""
### 1. Veri tipini yanlış tanımlamak
Örneğin kadın/erkek kategorik veridir; bu veriye t-test uygulanmaz.

### 2. Normal dağılıma bakmadan parametrik test kullanmak
Sürekli veri varsa önce dağılım kontrol edilir.

### 3. ANOVA anlamlıysa post-hoc yapmamak
ANOVA sadece “en az iki grup farklı” der; hangi grupların farklı olduğunu post-hoc gösterir.

### 4. Chi-square için hücre sayısını kontrol etmemek
Hücre sayıları düşükse Fisher Exact daha uygundur.

### 5. p<0.05 bulundu diye klinik olarak önemli sanmak
İstatistiksel anlamlılık ile klinik önem aynı şey değildir. Effect size raporlanmalıdır.

### 6. Korelasyonu nedensellik gibi yazmak
Korelasyon ilişki gösterir; neden-sonuç göstermez.

### 7. Regresyonda çok fazla değişken kullanmak
Özellikle küçük örneklemde model aşırı yüklenebilir.

### 8. Reliability analizini unutmak
Ölçümler gözlemci tarafından yapılıyorsa Kappa/ICC raporlamak önemlidir.
""")

st.divider()
st.caption("Research Statistics Assistant Plus | Eğitim ve araştırma planlama amacıyla hazırlanmıştır.")
