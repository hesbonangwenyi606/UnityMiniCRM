<template>
  <v-container fluid>
    <v-row>
      <v-col
        v-for="stage in stages"
        :key="stage"
        cols="12" md="2"
      >
        <v-card class="pa-2" outlined>
          <v-card-title class="text-h6 text-center">{{ stageLabels[stage] }}</v-card-title>
          <v-divider></v-divider>
          <div
            class="deal-list"
            @dragover.prevent
            @drop="onDrop(stage)"
          >
            <v-card
              v-for="deal in groupedDeals[stage]"
              :key="deal.id"
              class="mb-2 pa-2"
              outlined
              draggable="true"
              @dragstart="onDragStart(deal)"
            >
              <div>{{ deal.title }}</div>
              <div class="text-caption">${{ deal.amount }}</div>
            </v-card>
          </div>
        </v-card>
      </v-col>
    </v-row>
  </v-container>
</template>

<script>
import api from "@/services/api";
import { ref, onMounted, computed } from "vue";

export default {
  name: "DealPipeline",
  setup() {
    const deals = ref([]);
    const draggedDeal = ref(null);

    const stages = ["lead", "qualified", "proposal", "negotiation", "won", "lost"];
    const stageLabels = {
      lead: "Lead",
      qualified: "Qualified",
      proposal: "Proposal",
      negotiation: "Negotiation",
      won: "Won",
      lost: "Lost",
    };

    const groupedDeals = computed(() => {
      return stages.reduce((acc, stage) => {
        acc[stage] = deals.value.filter((d) => d.stage === stage);
        return acc;
      }, {});
    });

    const fetchDeals = async () => {
      try {
        const res = await api.get("/deals/");
        deals.value = res.data;
      } catch (err) {
        console.error("Failed to fetch deals:", err);
      }
    };

    const onDragStart = (deal) => {
      draggedDeal.value = deal;
    };

    const onDrop = async (newStage) => {
      if (!draggedDeal.value) return;
      try {
        await api.patch(`/deals/${draggedDeal.value.id}/update-stage/`, {
          stage: newStage,
        });
        draggedDeal.value.stage = newStage;
        draggedDeal.value = null;
      } catch (err) {
        console.error("Failed to update stage:", err);
      }
    };

    onMounted(fetchDeals);

    return {
      stages,
      stageLabels,
      groupedDeals,
      onDragStart,
      onDrop,
    };
  },
};
</script>

<style scoped>
.deal-list {
  min-height: 100px;
  display: flex;
  flex-direction: column;
}
</style>
