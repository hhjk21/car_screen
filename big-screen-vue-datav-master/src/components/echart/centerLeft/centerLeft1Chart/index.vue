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
        const res = await this.$http.get('myApp/centerLeft1')
        if (res.data.lastPieList) {
          this.cdata = res.data.lastPieList.slice(0, 8)
        }
      } catch (error) {
        console.error('获取品牌销量数据失败：', error)
        this.cdata = [
          { value: 15, name: "比亚迪" },
          { value: 12, name: "特斯拉" },
          { value: 10, name: "吉利" },
          { value: 8, name: "五菱" },
          { value: 6, name: "大众" },
          { value: 5, name: "丰田" },
          { value: 4, name: "本田" },
          { value: 3, name: "小鹏" }
        ]
      }
    }
  }
}
</script>

<style lang="scss" scoped>
</style>