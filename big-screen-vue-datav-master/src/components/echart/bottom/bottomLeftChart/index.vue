<template>
  <div>
    <Chart :cdata="cdata" />
  </div>
</template>

<script>
import Chart from './chart.vue'
export default {
  data () {
    return {
      cdata: {
        category: [],
        lineData: [],
        barData: [],
        rateData: []
      }
    };
  },
  components: {
    Chart,
  },
  mounted () {
    this.fetchData()
  },
  methods: {
    async fetchData () {
      try {
        const res = await this.$http.get('myApp/bottomLeft/')
        if (res.data && res.data.category) {
          this.cdata = {
            category: res.data.category,
            lineData: res.data.lineData,
            barData: res.data.barData,
            rateData: res.data.rateData
          }
          console.log('bottomLeft 品牌销量数据：', this.cdata)
        } else {
          this.useMockData()
        }
      } catch (error) {
        console.error('获取品牌销量数据失败：', error)
        this.useMockData()
      }
    },
    useMockData () {
      // 兜底数据
      this.cdata = {
        category: ['比亚迪', '大众', '丰田', '吉利', '特斯拉', '五菱', '本田', '小鹏', '宝马', '奔驰', '奥迪', '理想', '蔚来', '问界', '小米'],
        barData: [236129, 144792, 132140, 90530, 87620, 82410, 76350, 68240, 59430, 54280, 48760, 45320, 38920, 35680, 32450],
        lineData: [12, 15, 14, 10, 6, 5, 11, 8, 9, 7, 6, 5, 4, 3, 2],
        rateData: [0.85, 0.32, 0.21, 0.05, 0.02, -0.04, -0.08, -0.12, -0.18, -0.22, -0.28, -0.32, -0.38, -0.42, -0.46]
      }
    }
  }
};
</script>

<style lang="scss" scoped>
</style>