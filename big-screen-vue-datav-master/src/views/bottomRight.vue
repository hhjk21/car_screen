<template>
  <div id="bottomRight">
    <div class="bg-color-black">
      <div class="d-flex pt-2 pl-2">
        <span>
          <icon name="chart-area" class="text-icon"></icon>
        </span>
        <div class="d-flex">
          <span class="fs-xl text mx-2">汽车排行榜</span>
          <div class="decoration2">
            <dv-decoration-2 :reverse="true" style="width:5px;height:6rem;" />
          </div>
        </div>
      </div>
      <div class="row_list">
        <ul class="car_rank" style="width:100%;height:420px;overflow:auto">
          <li style="font-size:23px;">
            <div>销售排名</div>
            <div>图片</div>
            <div>汽车信息</div>
            <div>销售价格</div>
            <div>销售趋势</div>
            <div>保修时间</div>
            <div>上市时间</div>
          </li>
          <li v-for="car in carData" v-bind:key="car.rank">
            <div>{{car.rank}}</div>
            <div class="list_img"><img :src="car.carImg" style="width:100%;height:100%;" alt=""></div>
            <div class="list_info">
              <p>{{car.carName}}</p>
              <p>{{car.manufacturer}}/{{ car.model }}</p>
            </div>
            <div class="list_price">{{car.price}}万元</div>
            <div class="list_volume">{{car.volume}}辆</div>
            <div class="list_insure">{{car.insure}}</div>
            <div class="list_marketTime">{{car.marketTime}}</div>
          </li>
        </ul>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  data() {
    return {
      carData: []
    }
  },
  mounted() {
    this.fetchData()
  },
  methods: {
    fetchData() {
      this.$http.get('myApp/bottomRight/').then(res => {
        if (res && res.data) {
          this.carData = res.data
        }
      }).catch(err => {
        console.warn('bottomRight 接口异常，使用 mock 数据', err)
        this.carData = [
          { rank: 1, carImg: '', carName: '星愿', manufacturer: '吉利银河', model: '纯电动', price: '6.58-9.48', volume: '44274', insure: '3年/10万公里', marketTime: '2024-10' },
          { rank: 2, carImg: '', carName: 'Model Y', manufacturer: '特斯拉', model: '纯电动', price: '26.35-31.35', volume: '30766', insure: '4年/8万公里', marketTime: '2021-01' },
          { rank: 3, carImg: '', carName: '五菱宏光MINIEV', manufacturer: '五菱', model: '纯电动', price: '3.58-5.08', volume: '27337', insure: '3年/6万公里', marketTime: '2020-07' }
        ]
      })
    }
  }
};
</script>

<style lang="scss" class>
$box-height: 520px;
$box-width: 100%;
#bottomRight {
  padding: 14px 16px;
  height: $box-height;
  width: $box-width;
  border-radius: 5px;
  .bg-color-black {
    height: $box-height - 30px;
    border-radius: 10px;
    display: flex;
    flex-direction: column;
    overflow: hidden;
  }
  .text {
    color: #3EACE5;
    font-size: 16px;
    font-weight: bold;
  }
  //下滑线动态
  .decoration2 {
    position: absolute;
    right: 0.125rem;
  }
  .chart-box {
    margin-top: 16px;
    width: 170px;
    height: 170px;
    .active-ring-name {
      padding-top: 10px;
    }
  }
  //列表
  .row_list{
    list-style:none;
    .car_rank::-webkit-scrollbar {
      display:none;
    }
    .car_rank li {
    display:grid;
    -ms-grid-columns: 100px 150px 180px 120px 120px 110px 100px;
    grid-template-columns:100px 150px 180px 120px 120px 110px 100px;
    cursor:pointer;
    margin-left:23px;
    text-align:center;
    line-height:35px;
    font-size:14px;
    color:#c3cbde;
  }
  .car_rank li:first-child {
    font-weight:bold;
    font-size:16px;
    color:#3EACE5;
  }
  .car_rank .list_img {
    width:156px;
    height:80px;
  }
}
}
</style>