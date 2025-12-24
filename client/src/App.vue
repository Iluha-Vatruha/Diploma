<script setup>
import useUserProfileStore from '@/stores/UserProfileStore';
import { ref, onBeforeMount, watch } from 'vue';
import { useRouter } from 'vue-router';
import { storeToRefs } from 'pinia';
import { useRoute } from 'vue-router'; // Импортируем хук vue-router
import axios from "axios";
import Cookies from 'js-cookie';

const userProfileStore = useUserProfileStore()
const {
  is_auth, 
  role,
  user_id, 
  username
} = storeToRefs(userProfileStore);

// Получаем доступ к маршруту
const route = useRoute(); // Хук для получения маршрута
const extractedCode = ref(null); // Изначально null

onBeforeMount(async () => {

    axios.defaults.headers.common['X-CSRFToken'] = Cookies.get("csrftoken");

})

watch(is_auth, (newValue) => {
    if (newValue == true)
    {
        console.log("Измененные значения: ");
        console.log("is_auth", is_auth.value);
        console.log("user_id", user_id.value);
        console.log("username", username.value);
    }
})


watch(is_auth, () => {
    var newQuery = route.query

    if ('code' in newQuery) {
        extractedCode.value = newQuery.code; // Записываем значение в переменную
        console.log(`Кодовое значение: ${extractedCode.value}`);

        if (is_auth.value)
        {
            userProfileStore.verify(extractedCode);
        }
    } else {
        console.log('Параметр "code" не обнаружен.');
    }
})

async function Click() {
    userProfileStore.logout();
}

const add = ref({});

async function Add() {
    add.value.list = 3
    add.value.vent = 1
    add.value.quantity = 4

    await axios.post("/api/list-items/", {
        ...add.value,
    });
}

async function CreateOrder() {

    await axios.post("/api/orders/make-order/", {
    });
}

async function FillList() {
    
    const first = {
        vent: 1,
        characteristics: [
            { characteristic: 1, value: 5 }
        ],
        quantity: 1
    };

    const second = {
        vent: 1,
        characteristics: [
            { characteristic: 1, value: 10 },
            { characteristic: 2, value: 20 }
        ],
        quantity: 3
    };

    const list = [first, second];

    await axios.post("/api/lists/fill-list/", list);
}


</script>

<template>

    <router-view/>

</template>

<style>
    body {
        margin: 0;
        padding: 0;
        height: 100vh;
    }
    *, * > * {
        box-sizing: border-box;
    }
    #app {
        display: flex;
        flex-direction: column;
        height: 100%;
    }
</style>