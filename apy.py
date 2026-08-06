import streamlit as st
st.set_page_config(page_title="108 Dhanyavad App")

st.title("🙏 शरीर के प्रति 108 धन्यवाद - हर दिन 10 धन्यवाद ")

body_parts = ["41. धन्यवाद मेरी प्रत्येक धड़कन।",
"42. धन्यवाद मेरा रक्त।",
"43. धन्यवाद मेरी धमनियाँ।",
"44. धन्यवाद मेरी शिराएँ।",
"45. धन्यवाद मेरे फेफड़े।",
"46. धन्यवाद मेरी प्रत्येक श्वास।",
"47. धन्यवाद मेरा डायफ्राम।",
"48. धन्यवाद मेरा यकृत (लिवर)।",
"49. धन्यवाद मेरी पित्ताशय।",
"50. धन्यवाद मेरा अग्न्याशय।"


]
if "count" not in st.session_state:
    st.session_state.count = 40

part = body_parts[st.session_state.count % len(body_parts)]
st.header(part)

if st.button("Thank You"):
    st.session_state.count += 1

st.progress(min(st.session_state.count / 50, 1.0))
st.write(f"Count: {st.session_state.count}/50")

if st.session_state.count >= 50:
    st.success("🎉 शाब्बास अभिनंदन आज के आपने 10 धन्यवाद पूरे किए ")