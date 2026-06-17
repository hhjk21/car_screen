<template>
  <div>
    <Chart :cdata="cdata" />
  </div>
</template>

<script>
import Chart from './chart.vue';
export default {
  data () {
    return {
      cdata: {}
    }
  },
  mounted () {
    this.fetchData()
  },
  methods: {
    fetchData () {
      this.$http.get('myApp/centerRight2/').then(res => {
        if (res && res.data) {
          this.cdata = res.data
        }
      }).catch(err => {
        console.warn('centerRight2 接口异常，使用 mock 数据', err)
        this.cdata = {
          categories: ['0-5w', '5-10w', '10-20w', '20-30w', '30w以上'],
          barData: [50000, 120000, 180000, 80000, 30000],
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
  components: {
    Chart,
  }
}
</script>
