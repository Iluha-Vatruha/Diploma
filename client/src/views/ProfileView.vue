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
    let is_admin = ref( false );
    let statuses = [];
    const userProfileStore = useUserProfileStore();
    const {
        is_auth, 
        user_id,
        username,
        role,

        name,
        phone_number,
        email
    } = storeToRefs(userProfileStore);
    const router = useRouter();

    watch(is_auth, () => {
        if ( !is_auth.value ) {
            router.push("/login");
        } 
        if ( role.value.level == 1 || role.value.level == 2 ) {
            is_admin.value = true;
        }
    })
var modal = {}; 

  window.select_status = function ( params )
  {
    modal.close();
    let status = document.getElementById( params.order_id + '_select' );
    status.parentElement.classList = `app-status status-${params.status_role}`;
    status.parentElement.parentElement.parentElement.dataset.status = params.status_role;
    status.innerHTML = "";
    let opt = document.createElement('option');
    opt.value = params.new_value;
    opt.innerHTML = params.new_title;
    status.appendChild(opt);
    status.value = params.new_value;

    let data = new FormData();
    data.set('status', Number( params.new_value ));
    data.append(params.prop, params.value.files[0]);
    
    axios.put('/api/orders/' + params.order_id + '/', data );
  }
window.add_status_in_order = function ( params )
  {
    let new_status = statuses.data.find( ( item, i, array ) => {
        if ( item.id == params.status.value ) return true;
    });
    let new_level;
    if ( new_status.level != undefined ) {
      new_level = new_status.level;
    }
    if ( new_level == 2 ) {
      //modal open
      //have file
      console.log(params, modal);
      
      params.new_value = params.status.value;
      params.status.value = window.select_prev;

      modal.content.innerHTML = `
        <label>Чек</label>
        <input type="file" class="document-link-input" onchange="select_status({'prop': 'payment_receipt', 'order_id': '${params.order_id}', 'value': this, 'new_value': ${params.new_value}, 'status_role': ${new_level}, 'new_title': '${new_status.title}'})">
      `;
      modal.open();
    } else {
      params.status.parentElement.classList = `app-status status-${new_level}`;
      params.status.parentElement.parentElement.parentElement.dataset.status = new_level;
      params.status.innerHTML = "";
      let opt = document.createElement('option');
      opt.value = new_status.level;
      opt.innerHTML = new_status.title;
      params.status.appendChild(opt);
      params.status.value = new_status.level;
      console.log(new_status);
      
      axios.put('/api/orders/' + params.order_id + '/', {
        status:  new_status.id
      });
    }
  }
    async function init_profile () {
        let orders_dom = document.getElementsByClassName('orders-outer')[0];
        let orders_raw = await axios.get("/api/orders/", {});
        
        console.log(orders_raw);
        
        let orders = orders_raw.data.filter( ( order ) => {
            return order.user == user_id.value;
        } );
        orders.sort(function(a, b) {
            if (a.id > b.id) return -1;
            if (a.id == b.id) return 0;
            if (a.id < b.id) return 1;
        });
        console.log(orders);
        
        
        let order_items_raw = await axios.get("/api/order-items/", {});
        let order_items = order_items_raw.data.filter( ( order_item ) => {
            return order_item.order.user == user_id.value;
        } );
        console.log(order_items);
        
        
        let order_items_by_id = {};
        order_items.map(( item ) => {
            if ( order_items_by_id[ item.order.id ] == undefined ) {
                order_items_by_id[ item.order.id ] = [];
            }
            order_items_by_id[ item.order.id ].push(item);
        });
        
        let order_item_characteristics_raw = await axios.get("/api/order-item-characteristics/", {});
        let order_item_characteristics = order_item_characteristics_raw.data.filter( (order_item_characteristic) => {
            return order_item_characteristic.orderItem.order.user == user_id.value;
        } );
        
        let order_item_characteristics_by_id = {};
        order_item_characteristics.map(( item ) => {
            if ( order_item_characteristics_by_id[ item.orderItem.id ] == undefined ) {
                order_item_characteristics_by_id[ item.orderItem.id ] = [];
            }
            order_item_characteristics_by_id[ item.orderItem.id ].push(item);
        });
        let output = "";
        console.log(order_item_characteristics_by_id);
        
        for ( let order of orders ) {
            output += `<div class="order-outer"><div class="products-outer">`;
                
            for ( let order_key in order_items_by_id[order.id] ) {
                let order_item = order_items_by_id[order.id][order_key];
                if ( order_item_characteristics_by_id[order_item.id] === undefined ) {
                    continue;
                }
                // console.log(order_item_characteristics_by_id, order_item);
                console.log(order_items_by_id[order.id], order_item_characteristics_by_id[order_item.id], order_item.id);
                output += `<div class="product-outer"><div class="product-img-outer"><img src="${order_item.vent.picture}" alt=""></div><div class="product-data"><span class="product-title">${order_item.vent.title}</span>`
                for ( let order_item_characteristic of order_item_characteristics_by_id[order_item.id] ) {
                    output += `<div class="product-data-row"><label for="">${ order_item_characteristic.characteristic.title }</label><input type="number" name="" id="" readonly value="${ order_item_characteristic.value }"></div>`;
                }
                
                    output += `
                    <div class="product-data-row">
                                <label for="">Количество, шт</label>
                                <input type="number" name="" id="" readonly value="${ order_item.quantity }">
                            </div>
                            </div>
                            </div>`;
            }
            output += `</div>
             <div class="application-info">
                    <h2>Заявка № ${ order.id }</h2>
                    <div class="app-status status-${order.status.level}">
                        <select id="${order.id}_select" onfocus="window.select_prev = this.value" onchange="add_status_in_order({'prop': 'status', 'order_id': '${order.id}', 'status': this, 'status_role': ${order.status.level}});">
                            <option value="${order.status.id}">${order.status.title}</option>
                    `;

            statuses = await axios.get('/api/statuses/', {});
            statuses.data.forEach( ( status ) => {
                if ( ( order.status.level == 4 && status.level == 5 ) || ( order.status.level == 1 && status.level == 2 ) || (status.level == 6 && order.status.level == 0) ) {
                    output += `<option value="${status.id}">${status.title}</option>`;
                }
            });
            let date = new Date( Date.parse(order.created_at) );
            let day = (date.getDate() + '').length == 1 ? '0' + date.getDate() : date.getDate();
            let month = (date.getMonth() + '').length == 1 ? '0' + date.getMonth() : date.getMonth();
            let hours = (date.getHours() + '').length == 1 ? '0' + date.getHours() : date.getHours();
            let minutes = (date.getMinutes() + '').length == 1 ? '0' + date.getMinutes() : date.getMinutes();
            
            let date_str = day + '.' + month + '.' + date.getFullYear() + ' ' + hours + ':' + minutes;
             output += `</select></div>
                    <p>Дата составления: ${ date_str }</p>
                    <p>Ф.И.О: ${ username.value }</p>
                    <p>Телефон: 88005553535</p>
                    <p>E-mail: mail@mail.ru</p>
                    <p>Комментарий к заказу: ${ order.comment }</p>`
            if ( order.doc || order.task || order.payment_receipt ) {
                output += `<div class="documents">
                    <h3 class="section-title">Документы</h3>
                    <div class="documents-list">`;
                
                if ( order.doc != undefined && order.doc != "" ) {
                    output += `<a target="_blank" href="${order.doc}" class="document-link">
                            <i class="fas fa-file-pdf"></i>Документация
                    </a>`;
                }
                if ( order.task != undefined && order.task != "" ) {
                    output += `<a target="_blank" href="${order.task}" class="document-link">
                            <i class="fas fa-file-contract"></i>Техническое<br>задание
                    </a>`;
                }
                if ( order.payment_receipt != undefined && order.payment_receipt != "" ) {
                    output += `<a target="_blank" href="${order.payment_receipt}" class="document-link">
                        <i class="fas fa-file-invoice"></i> Чек об оплате
                </a>`;
                }
                output += `</div></div>`;
            }
            
                    
                output += `</div>
                </div>`;
             
        }
        orders_dom.innerHTML = output;

        modal = {
              obj: document.querySelector('.modal'),
              content: document.querySelector('.modal-content'),
              overlay: document.querySelector('.overlay'),
              close_btn: document.querySelector('.modal-close'),
              open: function () {
                this.obj.classList.add('active');
                this.overlay.classList.add('active');
              },
              close: function () {
                this.obj.classList.remove('active');
                this.overlay.classList.remove('active');
              }
            };
            modal.close_btn.addEventListener('click', function(e) {
              modal.close();
            });
    }
    onMounted(async () => {
    if ( user_id.value == null ) {
        watch(user_id, () => {
              init_profile();
        });
      } else {
        init_profile();
        if ( role.value && ( role.value.level == 1 || role.value.level == 2 ) ) {
            is_admin.value = true;
        }
      }
    });
    
    
</script>
<template>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <HeaderView/>
        <main>
        <div class="logout-outer">
            <span class="user">Пользователь: {{ username }}</span>
            <button class="btn btn-accent btn-logout" @click="userProfileStore.logout">Выйти</button>
        </div>
        <h1>Профиль</h1>
        <div class="profile">
            <span>Имя: {{ name }}</span>
            <span>Почта: {{ email }}</span>
            <span>Номер телефона: {{ phone_number }}</span>
        </div>
        <h1 v-if="!is_admin">Мои заказы:</h1>
        <div class="orders-outer">
            <!-- <div class="order-outer" v-for="order in orders">
                <div class="products-outer">
                    <div class="product-outer" v-for="order_item in order_items_by_id[order.id]">
                        <div class="product-img-outer"><img :src="order_item.vent.picture" alt=""></div>
                        <div class="product-data">
                            <span class="product-title">{{ order_item.vent.title }}</span>
                            <div class="product-data-row" v-for="order_item_characteristic in order_item_characteristics_by_id[order_item.id]">
                                <label for="">{{ order_item_characteristic.characteristic.title }}</label>
                                <input type="number" name="" id="" readonly value="{{ order_item_characteristic.value }}">
                            </div>
                            <div class="product-data-row">
                                <label for="">Количество, шт</label>
                                <input type="number" name="" id="" readonly value="{{ order_item.vent.quantity }}">
                            </div>
                        </div>
                    </div>
                </div>
                <div class="application-info">
                    <h2>Заявка № {{ order.id }}</h2>
                    <p>Дата составления: 25.05.2025</p>
                    <p>Ф.И.О: {{ username }}</p>
                    <p>Телефон: 88005553535</p>
                    <p>E-mail: mail@mail.ru</p>
                    <p>Комментарий к заказу: {{ order.comment }}</p>
                </div>
            </div> -->
        </div>
    </main>
    <FooterView/>
      <div class="modal">
    <!--   Svg иконка для закрытия окна  -->
    <svg class="modal-close" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M23.954 21.03l-9.184-9.095 9.092-9.174-2.832-2.807-9.09 9.179-9.176-9.088-2.81 2.81 9.186 9.105-9.095 9.184 2.81 2.81 9.112-9.192 9.18 9.1z"/></svg>
    <div class="modal-content"></div>
  </div>
  <div class="overlay"></div>
    <router-view/>
</template>
<style>
        *, * > * {
            box-sizing: border-box;
        }
        body {
            --gorizontal-field: 120px;
            --vertical-field: 2em;
            font-size: 18px;
        }
        main {
            padding: var(--vertical-field) var(--gorizontal-field);
        }
        .btn {
            border: none;
            outline: none;
            padding: 0;
            margin: 0;
        }
        .btn-accent {
            padding: 0.7em 1em;
            border-radius: 1em;
            background-color: orangered;
            color: white;
        }
        .btn-logout {
            padding: 0.7em 2.5em;
            font-size: 1.1em;
        }
        .logout-outer {
            display: flex;
            flex-direction: column;
            align-items: flex-end;
            gap: 1em;
        }
        .profile {
            display: flex;
            flex-direction: column;
            gap: 0.5em;
            padding-left: 0.1em;
            font-size: 1.1em;
        }
        .products-outer {
            border-right: 1px solid #aaaaaa;
        }
        .product-outer {
            display: flex;
            flex-wrap: nowrap;
            gap: 1em;
            padding: 1.5em;
            border-bottom: 1px solid #aaaaaa;
        }
        .product-outer:last-of-type {
            border-bottom: none;
        }
        .product-outer .product-img-outer {
            max-width: 30%;
            min-width: 80px;
            flex-grow: 1;
            /* border: 1px solid #aaaaaa; */
            /* border-radius: 10px; */
            /* overflow: hidden; */
        }
        .product-outer .product-img-outer img {
            width: 100%;
            max-height: 100%;
            object-fit: contain;
        }
        .product-outer .product-data {
            display: flex;
            flex-direction: column;
            gap: 0.6em;
            min-width: 100px;
            flex-grow: 1;
        }
        .product-outer .product-data .product-title {
            font-weight: 600;
            margin-bottom: 0.2em;
        }
        .product-outer .product-data .product-data-row {
            display: flex;
            justify-content: space-between;
            gap: 0.5em;
        }
        .product-outer .product-data input {
            width: 3em;
            text-align: center;
            border-radius: 0.5em;
            padding: 0.25em;
        }
        .product-outer .product-data input::-webkit-outer-spin-button,
        .product-outer .product-data input::-webkit-inner-spin-button {
            -webkit-appearance: none;
            margin: 0; 
        }
        .products-outer input {
            font-size: 1em;
            outline: none;
            border: 1px solid #aaaaaa;
            font-family: inherit;
        }
        .products-outer input:focus-visible {
            outline: none;
        }
        .orders-outer {
            display: flex;
            flex-direction: column;
            gap: 3em;
        }
        .order-outer {
            border: 1px solid #6e6e6e;
            border-radius: 1.5em;

            display: flex;
        }
        .products-outer, .application-info {
            width: 50%;
        }
        .order-outer .product-outer {
            border-bottom: 1px solid #6e6e6e;
            padding: 1.5em;
        }
        .order-outer .product-outer:last-of-type {
            border-bottom: none;
        }
        .application-info {
            padding: 1.5em;
        }
        .app-status {
            display: inline;
            padding: 8px 16px;
            border-radius: 20px;
            font-weight: 600;
        }
        .app-status select {
            font-size: inherit;
            font-family: inherit;
            font-weight: inherit;
            color: inherit;
            background: inherit;
            border: none;
        }
        .app-status select:focus-visible {
            outline: none;
        }
        
        .status-1, .status-3{
            background: #ffeaa7;
            color: #d35400;
        }
        
        .status-6 {
            background: #fd79a8;
            color: #c23616;
        }
        
        .status-5, .status-2, .status-4 {
            background: #55efc4;
            color: #27ae60;
        }
        
        .status-0 {
            background: #dfe6e9;
            color: #636e72;
        }
        .documents-list {
            display: flex;
            flex-direction: column;
            gap: 12px;
        }
        
        .document-link {
            display: flex;
            align-items: center;
            gap: 10px;
            color: #222222;
            text-decoration: none;
            font-weight: 500;
            transition: color 0.3s ease;
            padding: 8px;
            border-radius: 6px;
        }
        
        .document-link:hover {
            color: #FF8833;
            background: rgba(52, 152, 219, 0.1);
        }
        @media (max-width: 1500px) {
            body {
                --gorizontal-field: 7vw;
                --vertical-field: 2em;
            }   
        }
        @media (max-width: 1100px) {
            body {
                --gorizontal-field: 2vw;
                --vertical-field: 2em;
            }   
        }
        @media (max-width: 600px) {
            body {
                font-size: 16px;
            }
        }
        /* Стили для модальных окон */

.modal {

   /* Скрываем окна  */
   display: none;


   /*  Установаем ширину окна  */
   width: 100%;
   max-width: 500px;

   /*  Центрируем и задаем z-index */
   position: fixed;
   top: 50%;
   left: 50%;
   transform: translate(-50%, -50%);
   z-index: 30; /* Должен быть выше чем у подложки*/

   /*  Побочные стили   */
   box-shadow: 0 3px 10px -.5px rgba(0, 0, 0, .2);
   text-align: center;
   padding: 30px;
   border-radius: 3px;
   background-color: #fff;
   transition: 0.3s all;
}

/* Стили для кнопки закрытия */

.modal-close {
   width: 15px;
   height: 15px;
   position: absolute;
   top: 20px;
   right: 20px;
   fill: #444;
   cursor: pointer;
}
.modal-content {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    gap: 0.5em;
}
.active {
  display: block;
}
</style>