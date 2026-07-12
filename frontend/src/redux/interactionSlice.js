import { createSlice } from '@reduxjs/toolkit';

const initialState = {
  items: [],
};

const interactionSlice = createSlice({
  name: 'interactions',
  initialState,
  reducers: {
    addInteraction: (state, action) => {
      state.items.push(action.payload);
    },
  },
});

export const { addInteraction } = interactionSlice.actions;
export default interactionSlice.reducer;
