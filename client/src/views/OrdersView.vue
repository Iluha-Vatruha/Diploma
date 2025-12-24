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
    
    let inited = false;
    let statuses = [];
    window.select_prev = 0;
    const userProfileStore = useUserProfileStore();
    const {
        is_auth, 
        user_id,
        username,
        role
    } = storeToRefs(userProfileStore);
    const router = useRouter();
    watch(role, () => {
        if (!inited) {
            inited = true;
            init();
        }
    })
    window.modal = {};

  window.add_file_in_order = function ( params )
  {
    console.log(params.value);
    let data = new FormData();
    data.append(params.prop, params.value.files[0]);
    console.log(data);
    
    axios.put('/api/orders/' + params.order_id + '/', data);
  }
  window.select_status = function ( params )
  {
    window.modal.close();
    window.add_file_in_order(params);
    // let status = document.getElementById( params.order_id + '_select' );
    // status.parentElement.classList = `app-status status-${params.new_value}`;
    // status.parentElement.parentElement.parentElement.dataset.status = params.new_value;
    // status.value = params.new_value;
    // console.log(params.new_value);
    
    // axios.put('/api/orders/' + params.order_id + '/', {
    //   status: Number( params.new_value ) //??
    // });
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
      // params.new_value = params.status.value;
      // params.status.value = window.select_prev;

      window.modal.content.innerHTML = `
        <label>Чек</label>
        <input type="file" class="document-link-input" onchange="select_status({'prop': 'payment_receipt', 'order_id': '${params.order_id}', 'value': this, 'new_value': ${params.status.value}})">
        <button onclick="window.modal.close()" type="button" class="modal-close-btn">Сохранить без чека</button>`;
      window.modal.open();
    } else if ( new_level == 1 ) {
      // params.new_value = params.status.value;
      // params.status.value = window.select_prev;

      window.modal.content.innerHTML = `
        <label>Техническое задание</label>
        <input type="file" class="document-link-input" onchange="select_status({'prop': 'task', 'order_id': '${params.order_id}', 'value': this, 'new_value': '${params.status.value}'})">
        <button style="background: #FF8833;
                      color: white;
                      border: none;
                      border-radius: 6px;
                      padding: 10px 15px;
                      cursor: pointer;
                      font-weight: 600;
                      display: flex;
                      align-items: center;
                      margin-top: 5px;" 
          onclick="window.modal.close()" type="button" class="modal-close-btn">Сохранить без ТЗ</button>`;
      window.modal.open();
    } 
      params.status.parentElement.classList = `app-status status-${new_level}`;
      params.status.parentElement.parentElement.parentElement.dataset.status = new_level;
      params.status.innerHTML = "";
      let opt = document.createElement('option');
      opt.value = new_status.id;
      opt.innerHTML = new_status.title;
      params.status.appendChild(opt);
      axios.put('/api/orders/' + params.order_id + '/', {
        [ params.prop ]: Number( params.status.value ) //??
      });
  }
  onMounted(async () => {
    if (role.value) {
        inited = true;
        init();
    }
  });
  async function init () {
    let orders;
    console.log(role);
    
    // orders = await axios.get('/api/orders/with-items-and-characteristics/', {});
    if ( role.value.level == 1 ) {
      orders = await axios.get('/api/orders/with-items-and-characteristics/', {});
    } else if ( role.value.level == 2 ) {
      orders = await axios.get('/api/orders/for-master/', {});
    } else {
      router.push( '/' );
      return;
    }
    console.log(orders);
    
    orders.data.sort(function(a, b) {
        if (a.id > b.id) return -1;
        if (a.id == b.id) return 0;
        if (a.id < b.id) return 1;
    });
    console.log(orders);
    
    // console.log(orders);
    
    let orders_dom = document.getElementsByClassName('applications-list')[0];
    let output = "";
    for ( let key in orders.data ) {
      let order = orders.data[ key ];
      console.log(order);
      let user = await axios.get('/api/profiles/' + order.user + '/', {});
      console.log(user);
      let date = new Date( Date.parse(order.created_at) );
      let day = (date.getDate() + '').length == 1 ? '0' + date.getDate() : date.getDate();
      let month = (date.getMonth() + '').length == 1 ? '0' + date.getMonth() : date.getMonth();
      let hours = (date.getHours() + '').length == 1 ? '0' + date.getHours() : date.getHours();
      let minutes = (date.getMinutes() + '').length == 1 ? '0' + date.getMinutes() : date.getMinutes();
      
      let date_str = day + '.' + month + '.' + date.getFullYear() + ' ' + hours + ':' + minutes;
      output += `
        <div class="application" data-status="${order.status.level}">
          <div class="app-header">
            <div class="app-info">
              <div class="app-number">Заявка №${order.id}</div>
              <div class="app-date">Оформлена ${date_str}</div>
            </div>
            <div class="app-status status-${order.status.level}">
                <select id="${order.id}_select" onfocus="window.select_prev = this.value" onchange="add_status_in_order({'prop': 'status', 'order_id': '${order.id}', 'status': this, 'status_role': ${order.status.level + 1}});">
                    <option value="${order.status.id}">${order.status.title}</option>`
        statuses = await axios.get('/api/statuses/', {});
        console.log(statuses, order);
        
        // order.status.id = order.status.id - 6; //???
        console.log(user);
        
        statuses.data.forEach( ( status ) => {
          // status.id = status.id - 6;//???
            if ( (status.level !== order.status.level) && ( status.id == order.status.id + 1 || status.level == 6 ) && ( ( role.value.level == 1 && ( status.level == 0 || status.level == 1 || status.level == 6 || status.level == 2 || status.level == 3 ) ) || ( role.value.level == 2 && ( status.level == 4 ) ) ) ) {
                output += `<option value="${status.id}">${status.title}</option>`;
            }
        });
        output += `
                </select>
                </div>
            <button class="toggle-btn">
              <i class="fas fa-chevron-down"></i> Детали
            </button>
        </div>
        <div class="app-content">
        <div class="details-grid">
          <div class="customer-info">
            <h3 class="section-title">Информация о заказчике</h3>
            <div class="info-item">
              <span class="info-label">Заказчик: </span>
              <span class="info-value">${user.data.first_name}</span>
            </div>
            <div class="info-item">
              <span class="info-label">Телефон: </span>
              <span class="info-value">${user.data.phone_number}</span>
            </div>
            <!--<div class="info-item">
              <span class="info-label">Электронная почта: </span>
              <span class="info-value">${user.data.mail}</span>
            </div>-->
            <div class="info-item">
              <span class="info-label">Комментарий:</span>
              <span class="info-value">${order.comment}</span>
            </div>
          </div>
          <div class="documents">
            <h3 class="section-title">Документы</h3>
            <div class="documents-list">
            `;
            
            if ( order.doc != undefined && order.doc != "" ) {
              output += `<a href="${order.doc}" class="document-link">
                    <i class="fas fa-file-pdf"></i>Документация
              </a>`;
            }
            //  else if ( role.value.id == 1 ) {
            //   output += `
            //   <label>Документация</label>
            //   <input type="file" class="document-link-input" onchange="add_file_in_order({'prop': 'doc', 'order_id': '${order.id}', 'value': this})">
            //   `;
            // }
            if ( order.task != undefined && order.task != "" ) {
              output += `<a href="${order.task}" class="document-link">
                    <i class="fas fa-file-contract"></i>Техническое<br>задание
              </a>`;
            } 
            // else if ( role.value.id == 1 ) {
            //   output += `
            //   <label>Техническое<br>задание</label>
            //   <input type="file" class="document-link-input" onchange="add_file_in_order({'prop': 'task', 'order_id': '${order.id}', 'value': this})">
            //   `;
            // }
            if ( order.payment_receipt != undefined && order.payment_receipt != "" ) {
              output += `<a href="${order.payment_receipt}" class="document-link">
                    <i class="fas fa-file-invoice"></i> Чек об оплате
              </a>`;
            } 
            // else if ( role.value.id == 1 ) {
            //   output += `
            //   <label>Чек об оплате</label>
            //   <input type="file" class="document-link-input" onchange="add_file_in_order({'prop': 'payment_receipt', 'order_id': '${order.id}', 'value': this})">
            //   `;
            // }
            output += `</div></div></div>
            <div class="products">
              <h3 class="section-title">Детали заказа</h3>
            `;
        order.orderItems.map( ( order_item ) => {
          output += `
          <div class="product">
            <img class="product-image" src="${order_item.vent.picture}" alt="">
            <div class="product-title">
              ${order_item.vent.title}
            </div>
            <div class="product-specs">
            `;
            order_item.characteristics.map( ( char ) => {
              output += `<div class="spec">
                <span class="spec-label">${char.characteristic.title}:</span>
                <span class="spec-value">${char.value}</span>
              </div>`;
            });
            
          output += `<div class="spec">
            <span class="spec-label">Количество:</span>
            <span class="spec-value">${order_item.quantity}</span></div></div></div>`;
        });
          output += `</div>
        </div></div>
      `;
    };
    orders_dom.innerHTML = output;

    // Обработка раскрытия/скрытия деталей заявки
            const toggleButtons = document.querySelectorAll('.toggle-btn');
            
            toggleButtons.forEach(button => {
                button.addEventListener('click', function() {
                    const content = this.parentElement.nextElementSibling;
                    const icon = this.querySelector('i');
                    
                    content.classList.toggle('active');
                    
                    if (content.classList.contains('active')) {
                        icon.classList.remove('fa-chevron-down');
                        icon.classList.add('fa-chevron-up');
                        this.innerHTML = '<i class="fas fa-chevron-up"></i> Скрыть';
                    } else {
                        icon.classList.remove('fa-chevron-up');
                        icon.classList.add('fa-chevron-down');
                        this.innerHTML = '<i class="fas fa-chevron-down"></i> Детали';
                    }
                });
            });
            
            // Фильтрация заявок
            const filterButtons = document.querySelectorAll('.filter-btn');
            const applications = document.querySelectorAll('.application');
            
            filterButtons.forEach(button => {
                button.addEventListener('click', function() {
                    // Удаляем активный класс у всех кнопок
                    filterButtons.forEach(btn => btn.classList.remove('active'));
                    
                    // Добавляем активный класс текущей кнопке
                    this.classList.add('active');
                    
                    // Получаем фильтр
                    const filter = this.dataset.filter;
                    
                    // Применяем фильтр к заявкам
                    applications.forEach(app => {
                        if (filter === 'all') {
                            app.style.display = 'block';
                        } else {
                            if (app.dataset.status === filter) {
                                app.style.display = 'block';
                            } else {
                                app.style.display = 'none';
                            }
                        }
                    });
                    
                    // Показываем сообщение, если нет заявок
                    const visibleApplications = Array.from(applications).filter(app => 
                        app.style.display !== 'none'
                    );
                    
                    // Удаляем старое сообщение, если есть
                    const oldMessage = document.querySelector('.no-applications');
                    if (oldMessage) {
                        oldMessage.remove();
                    }
                    
                    // Если нет видимых заявок, показываем сообщение
                    if (visibleApplications.length === 0) {
                        const message = document.createElement('div');
                        message.className = 'no-applications';
                        message.innerHTML = `
                            <i class="fas fa-inbox" style="font-size: 3rem; margin-bottom: 15px;"></i>
                            <p>Заявки с выбранным статусом отсутствуют</p>
                        `;
                        document.querySelector('.applications-list').appendChild(message);
                    }
                });
            });
            window.modal = {
              obj: document.querySelector('.modal'),
              content: document.querySelector('.modal-content'),
              overlay: document.querySelector('.overlay'),
              close_btn: document.querySelector('.modal-close-btn'),
              close_icon: document.querySelector('.modal-close'),
              open: function () {
                this.obj.classList.add('active');
                this.overlay.classList.add('active');
              },
              close: function () {
                this.obj.classList.remove('active');
                this.overlay.classList.remove('active');
              }
            };
            // modal.close_btn.addEventListener('click', function(e) {
            //   modal.close();
            // });
            window.modal.close_icon.addEventListener('click', function(e) {
              window.modal.close();
            });
  }
  
</script>
<template>
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  <HeaderView/>
  <div class="container">
  <h1>
    Заказы
  </h1>
    <div class="filters">
      <button class="filter-btn active" data-filter="all">Все заявки</button>
      <button class="filter-btn" data-filter="0">	В обработке</button>
      <button class="filter-btn" data-filter="1">Ожидают оплату</button>
      <button class="filter-btn" data-filter="2">Оплаченые</button>
      <button class="filter-btn" data-filter="3">В производстве</button>
      <button class="filter-btn" data-filter="4">Выполненые</button>
      <button class="filter-btn" data-filter="5">Полученные</button>
      <button class="filter-btn" data-filter="6">Отмененные</button>
    </div>
    <div class="applications-list">
      
    </div>
  </div>
  <FooterView/>
  <div class="modal">
    <!--   Svg иконка для закрытия окна  -->
    <svg class="modal-close" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M23.954 21.03l-9.184-9.095 9.092-9.174-2.832-2.807-9.09 9.179-9.176-9.088-2.81 2.81 9.186 9.105-9.095 9.184 2.81 2.81 9.112-9.192 9.18 9.1z"/></svg>
    <div class="modal-content"></div>
  </div>
  <div class="overlay"></div>
     <router-view/>
</template>

<style scoped>
  * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            
        }
        
        body {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            color: #2c3e50;
            line-height: 1.6;
            padding: 20px;
            min-height: 100vh;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto 3em auto;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        
        header {
            text-align: center;
            margin-bottom: 30px;
            padding: 20px;
            background: white;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
        }
        
        h1 {
            font-size: 2.5rem;
            color: #2c3e50;
            margin-bottom: 10px;
        }
        
        .filters {
            display: flex;
            /* justify-content: space-between; */
            gap: 15px;
            margin-bottom: 30px;
            flex-wrap: wrap;
        }
        
        .filter-btn {
            padding: 10px 40px;
            background: white;
            border: none;
            border-radius: 30px;
            cursor: pointer;
            font-size: large;
            font-weight: 600;
            box-shadow: 0 3px 10px rgba(0, 0, 0, 0.1);
            transition: all 0.3s ease;
        }
        
        .filter-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.15);
        }
        
        .filter-btn.active {
            background: #FF8833;
            color: white;
        }
        
        .applications-list {
            display: flex;
            flex-direction: column;
            gap: 25px;
        }
        .applications-list ::v-deep {
        
        .application {
            background: white;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 5px 20px rgba(0, 0, 0, 0.1);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        
        .application:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.15);
        }
        
        .app-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 20px;
            background: #f8f9fa;
            border-bottom: 1px solid #eaeaea;
            cursor: pointer;
        }
        
        .app-info {
            flex: 1;
        }
        
        .app-number {
            font-size: 1.4rem;
            font-weight: 700;
            color: #2c3e50;
            margin-bottom: 5px;
        }
        
        .app-date {
            color: #7f8c8d;
            font-size: 1rem;
        }
        
        .app-status {
            padding: 8px 16px;
            border-radius: 20px;
            font-weight: 600;
            font-size: 0.9rem;
            margin-right: 15px;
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
        
        .toggle-btn {
            background: #FF8833;
            
            color: white;
            border: none;
            border-radius: 6px;
            padding: 10px 15px;
            cursor: pointer;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 8px;
            transition: 0.3s ease;
        }
        
        .toggle-btn:hover {
            background: #ff7310;
        }
        
        .app-content {
            display: none;
            padding: 25px;
        }
        
        .app-content.active {
            display: block;
            animation: fadeIn 0.5s ease;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }
        
        .details-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 30px;
            margin-bottom: 25px;
        }
        
        @media (max-width: 768px) {
            .details-grid {
                grid-template-columns: 1fr;
            }
        }
        
        .customer-info, .documents {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 10px;
        }
        
        .section-title {
            font-size: 1.2rem;
            color: #FF8833;
            margin-bottom: 15px;
            padding-bottom: 10px;
            border-bottom: 2px solid #FF8833;
        }
        
        .info-item {
            display: flex;
            flex-direction: column;
            margin-bottom: 15px;
        }
        
        .info-label {
            font-size: 0.9rem;
            color: #7f8c8d;
            margin-bottom: 5px;
        }
        
        .info-value {
            font-weight: 500;
            color: #2c3e50;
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
        
        .products {
            margin-top: 25px;
        }
        
        .product {
            display: flex;
            gap: 20px;
            padding: 20px;
            background: white;
            border-radius: 10px;
            box-shadow: 0 3px 10px rgba(0, 0, 0, 0.08);
            margin-bottom: 20px;
        }
        
        @media (max-width: 600px) {
            .product {
                flex-direction: column;
            }
        }
        
        .product-image {
            width: 180px;
            height: 180px;
            border-radius: 10px;
            object-fit: cover;
            box-shadow: 0 3px 10px rgba(0, 0, 0, 0.1);
        }
        
        .product-details {
            flex: 1;
        }
        
        .product-title {
            font-size: 1.3rem;
            color: #2c3e50;
            margin-bottom: 15px;
        }
        
        .product-specs {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
            gap: 15px;
        }
        
        .spec {
            display: flex;
            flex-direction: column;
        }
        
        .spec-label {
            font-size: 0.9rem;
            color: #7f8c8d;
            margin-bottom: 5px;
        }
        
        .spec-value {
            font-weight: 500;
            color: #2c3e50;
        }
        
        .no-applications {
            text-align: center;
            padding: 40px;
            background: white;
            border-radius: 12px;
            box-shadow: 0 5px 20px rgba(0, 0, 0, 0.1);
            color: #7f8c8d;
            font-size: 1.2rem;
        }
      }
      .overlay {

   /* Скрываем подложку  */
   display: none;

   position: fixed;
   top: 0;
   left: 0;
   width: 100%;
   height: 100%;
   background-color: rgba(0, 0, 0, .5);
   z-index: 20;
   transition: .3s all;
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
.modal-content {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    gap: 0.5em;
}
.modal-close {
   width: 15px;
   height: 15px;
   position: absolute;
   top: 20px;
   right: 20px;
   fill: #444;
   cursor: pointer;
}
.active {
  display: block;
}
</style>
