<script setup>
    import useUserProfileStore from '@/stores/UserProfileStore';
    import { useRouter } from 'vue-router';
    import { ref, watch, onActivated, onMounted, useTemplateRef } from 'vue';
    import { storeToRefs } from 'pinia';
    import axios from "axios";

    const userProfileStore = useUserProfileStore();
    const {
        is_auth, 
        role,
        user_id,
        username
    } = storeToRefs(userProfileStore);
    const router = useRouter();
    let is_admin = ref( false );
    let is_auth_btn = ref( false );
    var cart_count;
    window.getCartCount = async function ()
    {
        let list_items = await axios.get("/api/list-items/", {});
        
        cart_count.value = 0;
        list_items.data.map( ( list_item ) => {
            if ( list_item.list.user == user_id.value ) {
                cart_count.value += list_item.quantity;
            }
        });
    }
    watch(is_auth, () => {
        if ( is_auth.value ) {
            is_auth_btn.value = true;
        } else {
            is_auth_btn.value = false;
        }
        if ( role.value.level == 1 || role.value.level == 2 ) {
            is_admin.value = true;
        }
        if ( role.value ) {
            window.getCartCount();
        }
    })
    onMounted(() => {
        cart_count = ref( '' );
        if ( is_auth.value) {
            is_auth_btn.value = true;
        } else {
            is_auth_btn.value = false;
        }
        if ( role.value && ( role.value.level == 1 || role.value.level == 2 ) ) {
            is_admin.value = true;
        }
        if ( role.value ) {
            window.getCartCount();
        }
    })
</script>
<template>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
   <header>
        <RouterLink to="/" class="row logo">
            <img src="/img/icone/logo.png" alt="logo" class="logo-img">
            <div class="column">
                <div>
                    <p class="big-text" style="margin: 0;">
                        ИРКТЕХ
                    </p>
                </div>
                <div>
                    <p class="small-text" style="margin: 0;">
                        Надежность в ответственности
                    </p>
                </div>
            </div>
        </RouterLink>

        <div class="row header-content" v-if="!is_admin">
            <RouterLink to="/services">
                <p class="medium-text">
                    Услуги
                </p>
            </RouterLink>
            <RouterLink to="/vents">
                <p class="medium-text">
                    Заготовки
                </p>
            </RouterLink>
        </div>
        <div class="row header-content" v-if="is_admin">
            <RouterLink to="/services">
                <p class="medium-text">
                    Услуги
                </p>
            </RouterLink>
            <RouterLink to="/orders">
                <p class="medium-text">
                    Заказы
                </p>
            </RouterLink>
        </div>
        <RouterLink to="/login" class="header-btn btn-style1" v-if="!is_auth_btn">
            <span class="medium-text">
                Войти
            </span>
        </RouterLink>
        <div class="header-cart-outer">
            <RouterLink to="/cart" class="header-cart-inner" v-if="!is_admin" v-bind:data-value="cart_count">
                <i class="fa-solid fa-cart-shopping"></i>
            </RouterLink>
            <RouterLink to="/profile" class="header-btn btn-style1" v-if="is_auth_btn">
                <span class="medium-text">
                    Мой профиль
                </span>
            </RouterLink>
        </div>
    </header>
    
</template>
    <style scoped>
    header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-direction: row;

            width: 1280px;
            height: 64px;
            padding-left: 30px;
            padding-right: 30px;
            border-radius: 600px;


            background-color: #FFFFFF;
            margin: 0 auto;
            margin-top: 10px;
            margin-bottom: 20px;
        }
    header {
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
        .logo {
            gap: 10px;
        }

        .logo-img {
            width: 44px;
            height: 44px;
        }

        .header-content {
            flex-grow: 1;
            justify-content: space-around;
            padding-inline: 2em;
        }

        .header-btn {
            background-color: #222222;
            padding: 14px 30px;
            border-radius: 60px;
            transition: all 0.35s;
            position: relative;
            overflow: hidden;

        }
        .header-cart-outer {
            display: flex;
            gap: 1em;
        }
        .header-cart-inner {
            display: flex;
            position: relative;
            justify-content: center;
            align-items: center;
            padding-right: 1.5em;
            isolation: isolate;
        }
        .header-cart-inner::after {
            position: absolute;
            content: attr(data-value);
            right: 0.25em;
            top: 0.25em;
            aspect-ratio: 1 / 1;
            width: 1.5em;
            display: flex;
            border-radius: 51%;
            background-color: #FF8833;
            color: #222222;
            align-items: center;
            justify-content: center;
            z-index: -1;
        }
        .btn-style1 {
            display: block;
            position: relative;
            border-color: transparent;
            background-color: transparent;
            color: #FFFFFF;
            background-color: #222222;
        }

        .btn-style1 span {
            position: relative;
            z-index: 2;
        }

        .btn-style1::before,
        .btn-style1::after {
            width: 100%;
            height: 50%;
            position: absolute;
            left: 0;
            background-color: #FF8833;
            transition: all 0.25s;
            content: "";
            z-index: 1;
        }

        .btn-style1::before {
            top: 0;
            transform: translate(-100%, 0);
        }

        .btn-style1::after {
            bottom: 0;
            transform: translate(100%, 0);
        }

        .btn-style1:hover {
            color: #222222;
        }

        .btn-style1:hover::before,
        .btn-style1:hover::after {
            transform: translate(0, 0);
        }
    }
</style>