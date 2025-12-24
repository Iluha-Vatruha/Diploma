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
var list_count = ref(0);

window.submit_order = async function () {
  let contacts = make_contacts();
  await make_order(contacts);
  router.push("/profile");
}
window.make_contacts = function () {
  // console.log(document.getElementById('comment'));
  let contacts = document.getElementById('comment');
  let file_dom = document.getElementById('doc');
  const data = new FormData();
  data.append( "doc", file_dom.files[0]);
  data.set( "comment", contacts.value );
console.log(file_dom, data, file_dom.files[0]);

  return data;
}
window.make_order = async function (params) {
  console.log(params);
  await axios.post('/api/orders/make-order/', params );
  
//   for (let list of lists) {
//     // axios.delete('/api/lists/', {id: list.id});
//   }
//   let order = await axios.post('/api/orders/', {
//     "doc": null,
//     "doc": null,
//     "comment": "",
//     "payment_receipt": null,
//     "status": 3,
//     "user": user_id.value
// });

// for (let list_id in list_items_by_id ) {
//   let list_items = list_items_by_id[list_id];
//   for ( let list_item of list_items ) {
//     console.log(list_items_by_id, list_item);
//     let order_item = await axios.post('/api/order-items/', {
//       "quantity": list_item.quantity,
//       "order": order.data.id,
//       "vent": list_item.vent.id
//     });
//   }
// }
}
window.delete_prod = function (params) {
  // list_items_by_id[params.id].splice(params.i, 1);
  // list_item_characteristics_by_id[params.item_id].splice(params.i, 1);
  console.log(params);
  
  axios.delete('/api/list-items/' + params.id + '/', {});
  let prod = document.getElementById( params.dom_id );
  prod.remove();
  list_count--;
  
}
window.change_char_val = function ( params ) {
  let char = list_item_characteristics_by_id[params.id][params.i];
  // list_item_characteristics_by_id[params.id][params.i].value = document.getElementById(params.id_dom).value;
  console.log(char);
  
  axios.put( '/api/list-item-characteristics/' + char.id + '/', {
    "value": document.getElementById(params.id_dom).value,
    "listItem": char.listItem.id,
    "characteristic": char.characteristic.id
  });
}
window.change_quantity = function (  params ) {
  let item = list_items_by_id[params.id][params.i];
  
  // list_items_by_id[params.id][params.i].quantity = document.getElementById(params.id_dom).value;
  axios.put( '/api/list-items/' + item.id + '/', {
    "quantity": document.getElementById(params.id_dom).value,
    "list": item.list.id,
    "vent": item.vent.id
  });
}

var lists = [];
var list_items_by_id = {};
var list_item_characteristics_by_id = {};
watch(is_auth, () => {
    console.log(is_auth.value, !is_auth.value);
    
    if ( !is_auth.value ) {
        router.push("/login");
    }
});


    onMounted(async () => {
        console.log(user_id.value);
    if ( !is_auth.value ) {
        router.push("/login");
    }
      if ( user_id.value == null || user_id.value == undefined ) {
        watch(is_auth, () => {
            console.log(user_id, user_id.value);
            
              init_cart();
        });
      } else {
        init_cart();
      }
    });
    async function init_cart () {
        let lists_dom = document.getElementsByClassName('cart-outer')[0];
        let lists_raw = await axios.get("/api/lists/", {});
        console.log(lists_raw);
        
        
        console.log(user_id);
        
        lists = lists_raw.data.filter( ( list ) => {
            return list.user == user_id.value;
        } );
        console.log(lists);
        
        
        
        let list_items_raw = await axios.get("/api/list-items/", {});
        let list_items = list_items_raw.data.filter( ( list_item ) => {
            return list_item.list.user == user_id.value;
        } );
        console.log(list_items);
        
        list_count = list_items.length;
        let cart_word;
        if (list_count == 0) cart_word = 'товаров';
        if (list_count == 1) cart_word = 'товар';
        if (list_count > 1 && list_count < 5 ) cart_word = 'товара';
        if (list_count >= 5 && list_count <= 20 ) cart_word = 'товаров';
        if ( list_count > 20 && list_count % 10 < 5 ) cart_word = 'товар';
        if ( list_count > 19 && list_count % 10 >= 5 ) cart_word = 'товаров';
        let cart_h = document.getElementsByClassName('cart-h')[0];
        
        cart_h.innerHTML =  'В корзине ' + list_count + ' ' + cart_word + ':';
        list_items_by_id = {};
        list_items.map(( item ) => {
            if ( list_items_by_id[ item.list.id ] == undefined ) {
                list_items_by_id[ item.list.id ] = [];
            }
            list_items_by_id[ item.list.id ].push(item);
        });
        
        let list_item_characteristics_raw = await axios.get("/api/list-item-characteristics/", {});
        let list_item_characteristics = list_item_characteristics_raw.data.filter( (list_item_characteristic) => {
            return list_item_characteristic.listItem.list.user == user_id.value;
        } );
        
        list_item_characteristics_by_id = {};
        list_item_characteristics.map(( item ) => {
            if ( list_item_characteristics_by_id[ item.listItem.id ] == undefined ) {
                list_item_characteristics_by_id[ item.listItem.id ] = [];
            }
            list_item_characteristics_by_id[ item.listItem.id ].push(item);
        });
        let output = `<div class="products">`;
        console.log(lists, list_items_by_id, list_item_characteristics_by_id);
        
        for ( let list of lists ) {
            for ( let j = 0; j < list_items_by_id[list.id].length; j++ ) {
                let list_item = list_items_by_id[list.id][j];
                if ( !( list_item.id in list_item_characteristics_by_id ) ) continue;
                output += `<div class="product-outer" id="product-outer_${ list_item.vent.id }"><div class="product-img-outer"><img src="${list_item.vent.picture}" alt=""></div><div class="product-data"><span class="product-title">${list_item.vent.title}</span>`
                console.log(list_item_characteristics_by_id);
                console.log(list_item_characteristics_by_id[list_item.id]);
                
                for ( let i = 0; i < list_item_characteristics_by_id[list_item.id].length; i++ ) {
                  let list_item_characteristic = list_item_characteristics_by_id[list_item.id][i];
                  output += `<div class="product-data-row"><label for="">${ list_item_characteristic.characteristic.title }</label><input type="number" name="" id="${ list_item_characteristic.id }" oninput="window.change_char_val(${JSON.stringify({'id': list_item.id, 'i': i, 'id_dom': list_item_characteristic.id}).replace(/\"/ig, "'")})" value="${ list_item_characteristic.value }"></div>`;
                }
                
                    output += `
                    <div class="product-data-row">
                                <label for="">Количество, шт</label>
                                <input type="number" name="" id="${ list_item.vent.id }_q" oninput="window.change_quantity(${JSON.stringify({'id': list.id, 'i': j, 'id_dom': list_item.vent.id + '_q'}).replace(/\"/ig, "'")})" value="${ list_item.quantity }">
                            </div>
                            </div>
                            <div class="close" onclick="window.delete_prod(${JSON.stringify({'id': list_item.id, 'dom_id': 'product-outer_' + list_item.vent.id}).replace(/\"/ig, "'")})"></div>
                            </div>`;
            }
        }
        output += `</div>
              <div class="contacts-outer">
                <form action="" class="contacts" id="contacts_form">
                    <div class="contacts-inner">
                        <h2>Контактные данные:</h2>
                        <!--<div class="input-outer required">
                            <label for="">Ф.И.О.</label>
                            <input type="text">
                        </div>
                        <div class="input-outer required">
                            <label for="">Телефон</label>
                            <input type="text">
                        </div>
                        <div class="input-outer">
                            <label for="">E-mail</label>
                            <input type="text">
                        </div>-->
                        <div class="input-outer">
                            <label for="comment">Комментарий к заказу</label>
                            <textarea name="comment" id="comment"></textarea>
                        </div>
                        <div class="input-outer">
                            <label>Документация</label>
                            <input type="file" class="document-link-input" id="doc">
                        </div>
                    </div>
                    <button class="btn btn-accent" type="submit">Оформить заказ</button>
                </form>
            </div>
            </div>`;
        lists_dom.innerHTML = output;
      
        document.getElementById('contacts_form').addEventListener('submit', function(event) {
            event.preventDefault();
            window.submit_order();
        });
    }
</script>
<template>
  <HeaderView/>
<main>
        <h1 class="cart-h"></h1>
        <div class="cart-outer">
            
        </div>
     </main>
     <FooterView/>
     <router-view/>
</template>

<style scoped>
        /* main {
            padding: var(--vertical-field) 0;
        } */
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
        .cart-outer {
            display: flex;
            /* flex-wrap: wrap; */
            gap: 0.7em 1.5em;
            /* padding: var(--vertical-field) 0; */
        }
        .cart-outer ::v-deep {
         input {
            font-size: 1em;
            outline: none;
            border: 1px solid #aaaaaa;
            font-family: inherit;
        }
         input:focus-visible {
            outline: none;
        }
         textarea {
            font-size: 1em;
            outline: none;
            border: 1px solid #aaaaaa;
            font-family: inherit;
        }
         textarea:focus-visible {
            outline: none;
        }
         .products {
            width: calc(50% - 0.75em);
            border: 1px solid #aaaaaa;
            border-radius: 1.5em;
        }
        .products .product-outer {
            display: flex;
            flex-wrap: nowrap;
            gap: 1em;
            padding: 1.5em;
            border-bottom: 1px solid #aaaaaa;
        }
        .products .product-outer:last-of-type {
            border-bottom: none;
        }
        .products .product-outer .product-img-outer {
            max-width: 30%;
            min-width: 80px;
            flex-grow: 1;
            /* border: 1px solid #aaaaaa; */
            /* border-radius: 10px; */
            /* overflow: hidden; */
        }
        .products .product-outer .product-img-outer img {
            width: 100%;
            max-height: 100%;
            object-fit: contain;
        }
        .products .product-outer .product-data {
            display: flex;
            flex-direction: column;
            gap: 0.6em;
            min-width: 100px;
            flex-grow: 1;
        }
        .products .product-outer .product-data .product-title {
            font-weight: 600;
            margin-bottom: 0.2em;
        }
        .products .product-outer .product-data .product-data-row {
            display: flex;
            justify-content: space-between;
            gap: 0.5em;
        }
        .products .product-outer .product-data input {
            width: 3em;
            text-align: center;
            border-radius: 0.5em;
            padding: 0.25em;
        }
        .products .product-outer .product-data input::-webkit-outer-spin-button,
        .products .product-outer .product-data input::-webkit-inner-spin-button {
            -webkit-appearance: none;
            margin: 0; 
        }
        .products .product-outer .close {
            flex-shrink: 0;
            width: 30px;
            height: 30px;
            background-image: url(), linear-gradient(90deg, red, red);
            background-repeat: no-repeat;
            background-position: center;
            background-size: 70%, 100%;
            overflow: hidden;
            border-radius: 5px;
            border: 1px solid black;

            display: flex;
            justify-content: center;
            align-items: center;
        }
        .products .product-outer .close::after {
            position: relative;
            content: 'X';
            font-size: 1.2em;
            color: white;
        }
        .contacts-outer {
            width: calc(50% - 0.75em);
        }
        .contacts-outer .contacts-inner {
            display: flex;
            flex-direction: column;
            gap: 1.5em;
            padding: 1.5em;
            border-radius: 1.5em;
            border: 1px solid #aaaaaa;
            margin-bottom: 2em;
        }
        .contacts-outer .contacts-inner .input-outer {
            display: flex;
            flex-direction: column;
            gap: 0.5em;
        }
        .contacts-outer .contacts-inner .input-outer input, .contacts-outer .contacts-inner .input-outer textarea {
            width: 100%;
            padding: 0.5em;
            border-radius: 1.5em;
            border: 1px solid #aaaaaa;
        }
        .contacts-outer .contacts-inner .input-outer textarea {
            resize: none;
            height: 10em;
            padding: 0.75em;
        }
        .contacts button {
            width: 100%;
            font-size: 1.3em;
        }
    }
</style>
