<template>
  <div id="centerRight2">
    <div class="bg-color-black">
      <div class="title-bar">
        <span class="title-text">汽车销售价格分布</span>
      </div>
      <div class="body-box">
        <centerRight2Chart1 :cdata="barData" />
        <centerRight2Chart2 :cdata="pieData" />
      </div>
    </div>
  </div>
</template>

<script>
import centerRight2Chart1 from '@/components/echart/centerRight/centerRightChart/chart.vue'
import centerRight2Chart2 from '@/components/echart/centerRight/centerRight2Chart/chart.vue'

export default {
  data () {
    return {
      barData: {},
      pieData: {}
    }
  },
  mounted () {
    this.fetchData()
  },
  methods: {
    fetchData () {
      this.$http.get('myApp/centerRight2/').then(res => {
        if (res && res.data) {
          const data = res.data
          this.barData = {
            categories: data.categories,
            barData: data.barData
          }
          this.pieData = {
            pieData: data.pieData,
            total: data.total
          }
        }
      }).catch(err => {
        console.warn('centerRight2 接口异常，使用 mock 数据', err)
        this.barData = {
          categories: ['0-5w', '5-10w', '10-20w', '20-30w', '30w以上'],
          barData: [50000, 120000, 180000, 80000, 30000]
        }
        this.pieData = {
          pieData: [
            { name: '0-5w', value: 50000 },
            { name: '5-10w', value: 120000 },
            { name: '10-20w', value: 180000 },
            { name: '20-30w', value: 80000 },
            { name: '30w以上', value: 30000 }
          ],
          total: 460000
        }
      })
    }
  },
  components: { centerRight2Chart1, centerRight2Chart2 }
}
</script>

<style lang="scss" scoped>
#centerRight2 {
  $box-height: 410px;
  $box-width: 340px;
  padding: 5px;
  height: $box-height;
  width: $box-width;
  border-radius: 5px;
  .bg-color-black {
    padding: 5px;
    height: $box-height;
    width: $box-width;
    border-radius: 10px;
    display: flex;
    flex-direction: column;
  }
  .text {
    color: #c3cbde;
  }
  .title-bar {
    padding: 8px 12px;
  }
  .title-text {
    color: #c3cbde;
    font-size: 14px;
    font-weight: bold;
  }
  .body-box {
    flex: 1;
    border-radius: 10px;
    overflow: hidden;
    display: flex;
    flex-direction: column;
    padding-top: 5px;
    min-height: 0;
  }
}
</style>
