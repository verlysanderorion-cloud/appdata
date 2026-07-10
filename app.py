import streamlit as st
#menampilkan tombol
if st.button('Klik Saya'):
    st.success("Anda telah mengklik saya")

#menampilkan tombol dan video
st.title("Video dengan tombol")
if st.button("Tampilkan video"):
    st.video("https://youtu.be/xj3xEisC7D4?si=_Znqtt33NWEfbRLC")


#menampilkan sidebar
st.sidebar.title("Menu")

Menu=st.sidebar.selectbox("Plih menu",["Home","Tentang","Kontak","Foto","Video","Audio"])
if Menu == "Home":
    st.title("Selamat Datang di Halaman Home")
elif Menu == "Tentang":
    st.title("Ini Tentang Kami")
elif Menu == "Kontak":
    st.ttile("Kontak Kami")
elif Menu == "Foto":
    st.title("Foto")
    st.image("https://www.google.com/imgres?q=gambar%20jpg&imgurl=http%3A%2F%2Fwww.murdockcruz.com%2Fwp-content%2Fuploads%2F2016%2F12%2Fcontoh-png.png&imgrefurl=https%3A%2F%2Fwww.murdockcruz.com%2F2016%2F12%2F25%2Fperbedaan-format-jpg-png-dan-gif%2F&docid=UHSQiflvf_VHZM&tbnid=zZx3FSqN5M51yM&vet=12ahUKEwjY1-XEhO-UAxV6zTgGHfrfHC8QnPAOegQIHBAB..i&w=700&h=700&hcb=2&ved=2ahUKEwjY1-XEhO-UAxV6zTgGHfrfHC8QnPAOegQIHBAB")
elif Menu == "Video":
    st.title("Ini Video")
    st.video("https://youtu.be/Z5Q9xxqJfBE?si=7iguUWjpLjwFwtek")
else:
    st.title("Ini Audio")
    st.audio("https://open.spotify.com/track/7J4hbjjfYbBvGF2nQLksUs?si=81758a4d64704078")