<script setup>
import useUserProfileStore from '@/stores/UserProfileStore';
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';

const userProfileStore = useUserProfileStore()
let user = ref({});

function onLoginClick() {
    console.log("Click!!!")
    userProfileStore.login(user);
}
</script>

<template>
    <div class="login-container">
        <div class="wrapper">
            <h2>Авторизация</h2>
            <form @submit.prevent="onLoginClick">
                <div class="input-field">
                    <input type="text" v-model="user.username" required>
                    <label>Логин</label>
                </div>
                <div class="input-field">
                    <input type="password" v-model="user.password" required>
                    <label>Пароль</label>
                </div>

                <div class="forget">
                    <label>
                        <input type="checkbox" id="remember">
                        <p>Запомнить меня</p>
                    </label>
                    <a href="#">Забыли пароль?</a>
                </div>

                <button type="submit">Войти</button>

                <div class="register">
                    <p>Нет аккаунта? <br>
                        <a href="/register">Зарегистрироваться</a>
                    </p>
                </div>
            </form>
        </div>
    </div>
    <router-view/>
</template>

<style scoped>
@import url("https://fonts.googleapis.com/css2?family=Open+Sans:wght@200;300;400;500;600;700&display=swap");

.login-container {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 0 10px;
    background: #F4F4F4;
}

.wrapper {
    width: 400px;
    border-radius: 12px;
    padding: 40px;
    text-align: center;
    background: #FFFFFF;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

form {
    display: flex;
    flex-direction: column;
}

h2 {
    font-size: 2rem;
    margin-bottom: 30px;
    color: #222222;
}

.input-field {
    position: relative;
    border-bottom: 2px solid #E0E0E0;
    margin: 20px 0;
}

.input-field label {
    position: absolute;
    top: 50%;
    left: 0;
    transform: translateY(-50%);
    color: #666666;
    font-size: 16px;
    pointer-events: none;
    transition: 0.15s ease;
}

.input-field input {
    width: 100%;
    height: 40px;
    background: transparent;
    border: none;
    outline: none;
    font-size: 16px;
    color: #222222;
}

.input-field input:focus~label,
.input-field input:valid~label {
    font-size: 0.8rem;
    top: 10px;
    transform: translateY(-120%);
    color: #222222;
}

.forget {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin: 25px 0 35px 0;
    color: #222222;
}

#remember {
    accent-color: #222222;
}

.forget label {
    display: flex;
    align-items: center;
}

.forget label p {
    margin-left: 8px;
}

.wrapper a {
    color: #444444;
    text-decoration: none;
    transition: color 0.2s;
}

.wrapper a:hover {
    color: #222222;
    text-decoration: underline;
}

button {
    background: #FF8833;
    color: #FFFFFF;
    font-weight: 600;
    border: none;
    padding: 14px 20px;
    cursor: pointer;
    border-radius: 6px;
    font-size: 16px;
    border: 1px solid #000000;
    transition: all 0.3s ease;
    margin-top: 10px;
}

button:hover {
    background: #FFFFFF;
    color: #FF8833;
    border: 1px solid #FF8833;
}

.register {
    text-align: center;
    margin-top: 30px;
    color: #222222;
}

.register a {
    color: #222222;
    font-weight: 500;
}
</style>