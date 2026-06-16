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
      cdata: []
    }
  },
  components: {
    Chart,
  },
  mounted () {
    this.fetchData()
  },
  methods: {
    async fetchData() {
      try {
        const res = await this.$http.get('myApp/centerLeft1/')
        if (res.data.lastPieList) {
          this.cdata = res.data.lastPieList.slice(0, 8)
          console.log('品牌销量数据：', this.cdata)
        } else {
          this.useMockData()
        }
      } catch (error) {
        console.error('获取品牌销量数据失败：', error)
        this.useMockData()
      }
    },
    useMockData() {
      this.cdata = [
        { value: 236129, name: "比亚迪" },
        { value: 144792, name: "大众" },
        { value: 132140, name: "丰田" },
        { value: 90530, name: "吉利" },
        { value: 87620, name: "特斯拉" },
        { value: 82410, name: "五菱" },
        { value: 76350, name: "本田" },
        { value: 68240, name: "小鹏" }
      ]
    }
  }
}
</script>

<style lang="scss" scoped>
</style>