// 全部导入置顶
import Vue from 'vue';
import App from './App.vue';
import router from './router';
import store from './store';
import dataV from '@jiaminghi/data-view';
import echarts from 'echarts'
// 全局样式
import './assets/scss/style.scss';
// 图标组件
import Icon from 'vue-awesome/components/Icon';
import 'vue-awesome/icons/chart-bar.js';
import 'vue-awesome/icons/chart-area.js';
import 'vue-awesome/icons/chart-pie.js';
import 'vue-awesome/icons/chart-line.js';
import 'vue-awesome/icons/align-left.js';
// 请求接口（只导入一次）
import service from '@/api'

// 全局配置与挂载
Vue.config.productionTip = false;
Vue.prototype.$http = service
Vue.prototype.$echarts = echarts

// 全局注册组件/插件
Vue.component('icon', Icon);
Vue.use(dataV);

// 实例化Vue（router、store挂载消除未使用警告）
new Vue({
  router,
  store,
  render: h => h(App),
}).$mount('#app')

// new Vue({
//   router,
//   store,
//   render: (h) => h(App),
// }).$mount('#app');
