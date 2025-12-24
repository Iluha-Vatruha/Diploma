<script setup>
    import useUserProfileStore from '@/stores/UserProfileStore';
    import { useRouter } from 'vue-router';
    import { ref, watch, onMounted, useTemplateRef, onBeforeMount } from 'vue';
    import { storeToRefs } from 'pinia';
    import axios from "axios";
    import Cookies from 'js-cookie';

    import HeaderView from '@/views/HeaderView.vue';
    import FooterView from '@/views/FooterView.vue';

    onBeforeMount(async () => {
        axios.defaults.headers.common['X-CSRFToken'] = Cookies.get("csrftoken");
    })

    const userProfileStore = useUserProfileStore();
    const {
        is_auth, 
        user_id,
        username
    } = storeToRefs(userProfileStore);
    const router = useRouter();
    let is_cart = false;
    let cart_id;

    watch(user_id, () => {
        console.log(user_id);
        
    })
    window.add_to_cart =  async function (vent) {
        if ( !is_auth.value ) {
            router.push("/login");
        } 
        let carts = await axios.get("/api/lists/", {});
        console.log(carts, user_id.value);
        
        if ( !is_cart ) {
            carts.data.map((cart) => {
                console.log(cart);
                if ( cart.user == user_id.value ) {
                    is_cart = true;
                    cart_id = cart.id;
                }
            });
        }
        await axios.post("/api/list-items/", {quantity: 1, list: cart_id, vent: vent.id});
        let list_items = await axios.get("/api/list-items/", {quantity: 1, list: cart_id, vent: vent.id});
        let new_list_item;
        list_items.data.map((list_item) => {
            console.log(list_item, vent, cart_id);
            
            if (list_item.list.id == cart_id && list_item.vent.id == vent.id) {
                new_list_item = list_item;
            }
        });
        let chars_raw = await axios.get("/api/vent-characteristics/", {});
        let chars = [];
        chars_raw.data.map((char) => {
            console.log(new_list_item);
            
            if ( char.vent.id == vent.id ) {
                axios.post("/api/list-item-characteristics/", {value: 1, listItem: new_list_item.id, characteristic: char.characteristic.id});
            }
        });
        console.log('add?');
        
        window.getCartCount();
    }
    onMounted(async () => {
        let vents = await axios.get("/api/vents/", {});
        let vents_dom = document.getElementsByClassName('workpieces')[0];
        let output = "";
        
        vents.data.map(( vent ) => {
            console.log(JSON.stringify(vent));
            output += `
                <div class="workpieces-block row" data-id="${ vent.id }">
                    <img class="workpieces-img" src="${ vent.picture }">
                    <div class="column workpieces-content">
                        <p class="big-text workpieces-content-heading">${ vent.title }</p>
                        <button class="add-to-cart-btn" onclick="window.add_to_cart(${ JSON.stringify(vent).replace(/\"/ig, "'") })">Добавить в корзину</button>
                    </div>
                </div>`;
        });

        vents_dom.innerHTML = output;
    });
</script>
<template>
    <HeaderView/>
    <div class="workpieces">

    </div>
    <FooterView/>
    <router-view/>
</template>
<style scoped>
body {
    margin: 0 auto;
    width: 1280px;
    background-color: #F4F4F4;
    height: 100dvh;
}
#app {
    display: flex;
    height: 100%;
    flex-direction: column;
}
</style>
<style scoped>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

body {
    margin: 0 auto;
    width: 1280px;
    background-color: #F4F4F4;
    height: 100dvh;
}
.app {
    display: flex;
    height: 100%;
    flex-direction: column;
}
.workpieces{
    display: flex;
    flex-wrap: wrap;
    /* justify-content: space-between; */
    gap: 20px;
    padding: 0 var(--gorizontal-field);
}
.workpieces ::v-deep {
h1,
h2 {
    font-size: 44px;
    color: #FFFFFF;
}

h2 {
    color: #222222;
}

a {
    text-decoration: none;
    color: #222222;
}

.column {
    display: flex;
    flex-direction: column;
}

.row {
    display: flex;
    flex-direction: row;
}

.big-text {
    font-size: 24px;
}

.medium-text {
    font-size: 20px;
}

.small-text {
    font-size: 12px;
}

section {
    margin-bottom: 140px;
}

.workpieces-block {
    width: 30%;
    height: 250px;
    background-color: #FFFFFF;
    padding: 10px;
    border-radius: 10px;
    transition: all 0.3s ease;
    box-shadow: 0 2px 5px rgba(0,0,0,0.1);
    position: relative;
    overflow: hidden;
}
.workpieces-block:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 15px rgba(0,0,0,0.1);
}
.workpieces-block::after {
    content: '';
    position: absolute;
    bottom: 0;
    left: 0;
    width: 100%;
    height: 3px;
    background-color: #FF8833;
    transform: scaleX(0);
    transform-origin: right;
    transition: transform 0.3s ease;
}
.workpieces-block:hover::after {
    transform: scaleX(1);
    transform-origin: left;
}
.workpieces-content{
    margin-left: 10px;
    text-align: left;
    justify-content: space-between;
}
.workpieces-content-heading{
    height: 100px;
    display: block;
}
.workpieces-img {
    transition: transform 0.3s ease;
    width: 46%;
    object-fit: contain;
}
.workpieces-block:hover .workpieces-img {
    transform: scale(1.05);
}
button{
    width: 180px;
    padding: 15px;
    border-radius: 30px;
    border: 1px solid #FFFFFF;
    color: #222;
    background-color: #FF8833;
    cursor: pointer;
}
.add-to-cart-btn {
    width: 180px;
    padding: 15px;
    border-radius: 30px;
    border: 1px solid #FFFFFF;
    color: #222;
    background-color: #FF8833;
    cursor: pointer;
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
}

.add-to-cart-btn:hover {
    background-color: #e67329;
    transform: translateY(-2px);
    box-shadow: 0 4px 8px rgba(255, 112, 10, 0.3);
}

.add-to-cart-btn:active {
    transform: translateY(0);
}

.add-to-cart-btn::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
    transition: 0.5s;
}

.add-to-cart-btn:hover::before {
    left: 100%;
}

/* Анимация при клике */
@keyframes clickEffect {
    0% {
        transform: scale(1);
    }
    50% {
        transform: scale(0.95);
        color: red;
    }
    100% {
        transform: scale(1);
    }
}

.add-to-cart-btn:focus-visible {
    animation: clickEffect 0.3s ease;
}
}
</style>


